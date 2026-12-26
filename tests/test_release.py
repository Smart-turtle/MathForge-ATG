"""End-to-end CLI checks and independent sparse construction tests."""
from fractions import Fraction as Q
from itertools import product
import json
from pathlib import Path
from random import Random
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills/mathforge/scripts"
sys.path[:0] = [str(SCRIPTS), str(ROOT/"benchmark")]
import atg
import atg_source
import run as benchmark


def cli(file, *args, data=None, check=True):
    return subprocess.run([sys.executable, "-B", "-X", "utf8", str(file), *args],
                          input=data, capture_output=True, encoding="utf8", check=check,
                          timeout=25, cwd=ROOT)


class SparseConstruction(unittest.TestCase):
    def setUp(self):
        self.example = json.loads((ROOT/"examples/two-branches.json").read_text(encoding="utf8"))

    def test_sharp_example(self):
        out = json.loads(cli(SCRIPTS/"atg.py", "realize", data=json.dumps(self.example)).stdout)
        self.assertEqual(out["target_ranks"], [8,16,2])
        self.assertEqual(out["branch_ranks"], [[3,5,2],[2,4,2]])
        self.assertEqual(out["relative_squared"], "7/16")
        self.assertTrue(out["sharp_for_integral_rank_budgets"])

    def test_budget_is_enforced(self):
        self.example["widths"][0][1] = 4
        out = atg.realize(**self.example)
        self.assertFalse(out["within_budgets"])
        self.assertFalse(out["sharp_for_integral_rank_budgets"])
        self.assertEqual(out["failed_branch_cut"], [[1,2]])

    def test_duplicate_or_invalid(self):
        for row in ([2,0], [1,0], [-1,1], [8,0], [0,2], [0], [False,0], [0,"0"]):
            self.example["kept"][0].append(row)
            with self.assertRaises(ValueError):
                atg.realize(**self.example)
            self.example["kept"][0].pop()

    def test_sparse_against_dense(self):
        rng = Random(104)
        for _ in range(100):
            sites = list("ABCD")
            labels = [[rng.sample(sites, rng.randint(1,4)), rng.choice([2,3])] for _ in range(3)]
            support = list(product(*(range(d) for _,d in labels)))
            rng.shuffle(support)
            kept = [list(t) for t in support[:rng.randint(0,len(support))]]
            y = atg.realize(sites, labels, [[100,100,100]], [kept])
            words = {tuple(tuple(a[j] for j,(s,_) in enumerate(labels) if x in s) for x in sites)
                     for a in kept}
            expected = []
            for i in range(1,4):
                rows, cols = {v[:i] for v in words}, {v[i:] for v in words}
                expected.append(atg.matrix_rank([[int(x+y in words) for y in cols] for x in rows]))
            self.assertEqual(y["branch_ranks"],[expected])
            self.assertEqual(Q(y["relative_squared"]),1-Q(len(kept),len(support)))

    def test_internal_indices_need_actual_rank(self):
        # Four assignments but only one nonzero direction in the middle flattening.
        y = atg.realize(list("ABCD"),[[list("AB"),2],[list("CD"),2]],
                        [[2,1,2]],[[[0,0],[0,1],[1,0],[1,1]]])
        self.assertTrue(y["within_budgets"])
        self.assertEqual(y["branch_ranks"],[[2,1,2]])


class Release(unittest.TestCase):
    def test_replay_public_examples(self):
        for path in (ROOT/"skills/mathforge/references/atg-use.md", ROOT/"README.md",ROOT/"README.zh-CN.md"):
            if not path.exists():
                self.fail(f"Missing {path.name}")
            examples = 0
            for line in path.read_text(encoding="utf8").splitlines():
                if line.startswith("'{") and "atg.py " in line:
                    data, cmd = line[1:].split("' | python ",1)
                    out = cli(SCRIPTS/"atg.py",cmd.split()[-1],data=data)
                    self.assertIsInstance(json.loads(out.stdout),dict)
                    examples += 1
            self.assertGreater(examples,0)

    def test_offline_index(self):
        cards = atg_source.cards("en")
        self.assertEqual(len(cards),26)
        self.assertEqual(len(atg_source.FILES),40)
        self.assertEqual(sum(len(locs) for paper in atg_source.INDEX.values() for locs in paper.values()),7324)
        for lang in ("en","zh"):
            out = cli(SCRIPTS/"atg_source.py","--lang",lang,"--card","W2","A1","--json")
            self.assertEqual([q["id"] for q in json.loads(out.stdout)["cards"]],["W2","A1"])
        for paper in ("ATG","SAC"):
            out=cli(SCRIPTS/"atg_source.py",paper,"thm:A3")
            self.assertIn(atg_source.link(paper)+"#L",out.stdout)

    def test_corrupted_cache_not_used(self):
        with TemporaryDirectory() as d:
            cache = atg_source.CACHE
            try:
                atg_source.CACHE = Path(d)
                with self.assertRaises(ValueError):
                    atg_source.load("ATG")
                tampered = Path(d)/atg_source.REV/"ATG.tex"
                tampered.parent.mkdir()
                tampered.write_bytes(b"changed")
                with self.assertRaisesRegex(ValueError, "Digest mismatch"):
                    atg_source.load("ATG", True)
                self.assertEqual(tampered.read_bytes(),b"changed")
            finally:
                atg_source.CACHE = cache

    def test_invalid_cli(self):
        for cmd, data in (("rank",'{"r":-1,"eps":0}'),("select","[]"),("code","{}"),("realize","bad")):
            out = cli(SCRIPTS/"atg.py",cmd,data=data,check=False)
            self.assertNotEqual(out.returncode,0)
            self.assertNotIn("Traceback",out.stderr)


class Benchmark(unittest.TestCase):
    def setUp(self):
        self.qs = benchmark.read_questions()
        self.key = benchmark.read_key(self.qs)

    def test_export_and_key(self):
        cli(ROOT/"benchmark/run.py","check")
        for lang in ("en","zh"):
            prompts = list(benchmark.export(self.qs,lang))
            self.assertEqual(len(prompts),24)
            self.assertTrue(all(set(p)=={"id","prompt"} for p in prompts))
            self.assertTrue(all(self.qs[p["id"]]["question"][lang] in p["prompt"] for p in prompts))
        self.assertEqual(benchmark.grade(self.qs,self.key,self.key)["correct"],len(self.qs))

    def test_missing_wrong_unknown(self):
        pred = {"MF01":{"answer":"c"},"MF02":{"answer":"b"}}
        out = benchmark.grade(self.qs,self.key,pred)
        self.assertEqual((out["correct"],out["total"],out["wrong"],len(out["missing"])),(1,24,["MF02"],22))
        for bad in ({"MF00":{}},{"MF01":{"answer":"BC"}},{"MF01":{"answer":""}}):
            with self.assertRaises(ValueError):
                benchmark.grade(self.qs,self.key,bad)

    def test_duplicate_id(self):
        with TemporaryDirectory() as td:
            file=Path(td)/"duplicate.jsonl"
            file.write_text('{"id":"MF03","answer":"C"}\n'*2,encoding="utf8")
            with self.assertRaisesRegex(ValueError,"duplicate"):
                benchmark.records(file)

    def test_independent_numeric_targets(self):
        def choice(i):
            k=f"MF{i:02d}"
            return self.qs[k]["choices"]["ABCD".index(self.key[k]["answer"])]["en"]
        self.assertEqual(choice(5), str(atg.rank(37,0,12,18)["optimum_one_cut"]))
        self.assertEqual(choice(6), str(atg.rank(50,"3/5",1,6)["optimum_one_cut"]))
        w=atg.witness([[1,"1/7"],[7,1]],7,7)
        self.assertEqual(choice(7),f"{w['rank']}, {w['relative_squared']}")
        self.assertEqual(choice(8),str(atg.rank(80,"1/12",3,10)["grid_bound"]))
        caps=atg.chain(list("PQRS"),[[list("PQR"),7],[list("QS"),3]],[[7,21,3]])
        self.assertEqual(choice(9),str(tuple(caps["prefix_ranks"])).replace(" ",""))
        self.assertEqual(choice(10),atg.chain(list("ABC"),[[list("ABC"),10]],[[9,2],[2,9]])["sum_min"])
        self.assertEqual(choice(11),str(1-Q(5,8)))
        self.assertEqual(choice(13),str(atg.width([(0,0),(6,0),(0,8),(1,1)])[0]*2))
        self.assertEqual(choice(14),str(atg.width([(2,0),(5,0),(13,0)])[0]*3))
        self.assertEqual(choice(15),str(atg.matrix_rank([[1,0,0,1],[0,1,1,0]])))
        self.assertEqual(choice(16),str(3*atg.log2(2**45)[0]/45))
        self.assertEqual(atg.height(["-6/5","8/5",0])["height"],"ln(25)/2")
        self.assertEqual(choice(17),"ln 5")
        self.assertEqual(choice(18),atg.select(1,[["1/9","1/3"],["1/10","1/2"]])["bad_mass_at_most"])
        self.assertTrue(choice(19).startswith("No") and not atg.select("2/3",[["1/3","1/2"]])["strict_selection"])
        self.assertEqual(choice(20),str(max(map(min,[(0,2),(2,0)]))))
        left,right=atg.window("1/3",[[1,9,2]],[[3,27,3]])["g_given_f"]
        self.assertTrue(Q(left)<atg.ln_int(3)[0]*4/3<Q(right))
        self.assertEqual(choice(21),"(4/3) ln 3")
        self.assertEqual(choice(22),f"({3*5},7)")


if __name__ == "__main__":
    unittest.main()
