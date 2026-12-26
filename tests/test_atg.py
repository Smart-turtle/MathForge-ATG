"""Run with python -B tests/test_atg.py. No network, no nonstandard Python packages."""
import itertools
import json
from fractions import Fraction as Q
from math import ceil
from pathlib import Path
from random import Random
import re
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/mathforge/scripts"))
import unittest

import atg
import atg_source as source


def encloses(value, target):
    if isinstance(value, list):
        return Q(value[0]) <= target <= Q(value[1])
    return Q(value) == target


class Arithmetic(unittest.TestCase):
    def test_exact_despite_denominator(self):
        self.assertEqual(atg.rank(64, 0, 4, 64)["optimum_one_cut"], 64)
        self.assertEqual(atg.rank(7, "1/100", 24, 2)["optimum_one_cut"], 7)

    def test_close_integer_bounds(self):
        for r in [1, 3, 10, 64, 100, 1000]:
            for k in range(100):
                e = Q(k, 100)
                self.assertEqual(atg.rank(r, e, 1, 9)["optimum_one_cut"], ceil((1-e**2)*r))
        self.assertEqual(atg.rank(64, "1/10", 4, 64)["rank_at_least"], 54)

    def test_rank_against_small_matrix_enumeration(self):
        # All two-by-two numerators in [-2,2], including rank zero and composite moduli.
        for h, m in ((1, 4), (2, 2), (3, 6)):
            for a,b,c,d in itertools.product(range(-2, 3), repeat=4):
                z = [[Q(a,h), Q(b,h)], [Q(c,h), Q(d,h)]]
                w = atg.witness(z, h, m)
                r = 2 if a*d != b*c else int(any([a,b,c,d]))
                self.assertEqual(w["rank"], r)
                sq = sum(min((y-x-m*t)**2 for t in range(-2,3))
                         for y, x in zip([1,0,0,1], z[0]+z[1]))
                self.assertEqual(Q(w["error_squared"]), sq)
                if sq < 2:
                    upper = atg.root(sq/2)[1]
                    self.assertLessEqual(atg.rank(2, upper, h, m)["rank_at_least"], r)

    def test_rational_lift(self):
        for h in [2, 3, 5, 10, 101]:
            z = [[1, Q(1,h)], [h,1]]
            w = atg.witness(z, h, h)
            self.assertEqual(w["rank"], 1)
            self.assertEqual(w["correction"], [[0,0],[-h,0]])
            self.assertEqual(Q(w["relative_squared"]), Q(1,2*h*h))

    def test_incompatible_input(self):
        for f, args in [(atg.rank,(2,1)), (atg.rank,(0,0)), (atg.rank,(1,-1)),
                        (atg.rank,(1,0,1,1)), (atg.rank,(True,0)), (atg.height,([0,0],)),
                        (atg.witness,([[Q(1,2)]],1,2)), (atg.witness,([[1]],1,2,None,[[1]])),
                        (atg.select,(1,[(1,0)])), (atg.select,(1,[(-1,1)]))]:
            with self.assertRaises(ValueError):
                f(*args)

    def test_selection(self):
        for mass, expected in [("3/5",False),("599/1000",False),("601/1000",True)]:
            st = atg.select(mass,[("1/20","1/4"),("1/10","1/4")])
            self.assertEqual(st,dict(bad_mass_at_most="3/5",strict_selection=expected))

    def test_projective_invariance(self):
        for c in (Q(-2,11),Q(1,5),333):
            self.assertEqual(atg.height([c,2*c,0])["height"],"ln(5)/2")
        self.assertEqual(atg.height(["1/3"])["nats"],"0")

    def test_preserve_modulus(self):
        result = atg.amplify("4/5",1,1,128,True)
        self.assertEqual(result["k"],23)
        self.assertEqual((result["modulus_bits"], result["denominator_bits"]),(1,23))
        self.assertFalse(atg.amplify("4/5",1,1,128,True,1)["excluded"])
        with self.assertRaises(ValueError):
            atg.amplify("4/5",1,1,128,False)

    def test_conditional_window(self):
        f, g = [[1,4,2]], [[2,8,3]]
        val = atg.window("1/2",f,g)
        ln2 = Q("0.69314718055994530941723212")
        for key, k in zip(("f","g","g_given_f","join","meet"),(2,3,2,4,1)):
            self.assertTrue(encloses(val[key], k*ln2))
        self.assertTrue(encloses(atg.window("1/2",g,f)["g_given_f"],ln2))
        with self.assertRaises(ValueError):
            atg.window(1, f+g, [])


class Geometry(unittest.TestCase):
    def test_search_and_replay(self):
        sites = list("BADC")
        y = [(sites,6)]
        terms = [[(list("ABC"),5)],[(list("BCD"),5)]]
        self.assertFalse(atg.search(sites,y,terms,max_orders=1)["exhausted"])
        for k in range(1,4):
            for side in itertools.combinations(sites,k):
                ranks = [atg.crossing(list(atg.factors(row,sites)),set(side)) for row in terms]
                self.assertGreaterEqual(sum(ranks),6)
        out = atg.search(sites,y,terms)
        self.assertTrue(out["excluded"])
        self.assertEqual(out["certificate"], atg.chain(out["order"],y,out["widths"]))
        self.assertEqual(out["certificate"]["sum_min"],"1/3")
        self.assertEqual(atg.search(sites,y,[y]),dict(excluded=False,orders_tested=12,exhausted=True))

    def test_search_never_excludes_explicit_truncation(self):
        for n in range(2,7):
            sites = list(range(n))
            for q, kept, eps in [(4,3,"1/2"),(9,8,"1/3"),(25,9,"4/5")]:
                # One diagonal of dimension kept pads to the truncation of D(q).
                out = atg.search(sites, [(sites,q)], [[(sites,kept)]], eps, 1, 15)
                self.assertFalse(out["excluded"])
                self.assertTrue(out["exhausted"])

    def test_prefix_joint_and_attainment(self):
        data = atg.chain("ABCD",[(list("ABC"),6),(list("BD"),3)],
                         [[5,4,3],[1,14,3]],"1/3",1,9)
        self.assertEqual(data["prefix_ranks"],[6,18,3])
        self.assertEqual(data["individually_failed"],[])
        self.assertTrue(data["excluded_by_joint_bound"])
        self.assertEqual(data["sum_min"],"7/18")
        # Compute all three matrix ranks of both actual sparse tensors.
        for kept, ranks in [([(1,0),(1,1),(1,2),(2,0)],[2,4,3]),
                             ([(0,0),(0,1),(0,2)],[1,3,3])]:
            words = [(a,(a,j),a,j) for a,j in kept]
            for k, expected in enumerate(ranks,1):
                rows, cols = {w[:k] for w in words}, {w[k:] for w in words}
                self.assertEqual(atg.matrix_rank([[int(x+y in words) for y in cols] for x in rows]), expected)

    def test_width_and_slots(self):
        p = dict(a=[0,0],b=[3,0],c=[0,4],u=[1,1])
        y = [(["a","b","c"],4), (["a","b"],2), (["a"],3)]
        res = atg.network(p,y,cut=["b"])
        self.assertEqual([res[k] for k in ("width","price_bits","norm_squared","slots","cut_rank")],
                         ["6","15",24,768,8])
        self.assertEqual(atg.network({"a":[1,1]},[(['a'],4)])["price_bits"],"0")
        self.assertEqual(atg.network({"a":[1,1],"b":[4,5]},[(['a','b'],2)])["price_bits"],"5")

    def test_network_indices(self):
        p = dict(a=[0,0],b=[1,0])
        for labels in [([],),[([],1)],[(['a','a'],1)],[(['c'],1)],[(['a'],0)]]:
            with self.assertRaises(ValueError):
                atg.network(p,labels)
        with self.assertRaises(ValueError):
            atg.network(dict(a=[0,0],b=[0,0]),[])

    def test_price_error_guards(self):
        p,y = dict(a=[0,0],b=[2,0]), [(["a","b"],1024)]
        def case(e):
            return atg.network(p,y,[[]],error=dict(b=0,q=1,eps=e,center=[1,0]))
        self.assertIn("L=0",case("1/33")["method"])
        self.assertNotIn("L=0",case("1/32")["method"])
        self.assertTrue(case("1/20")["excluded_by_price"])
        self.assertIsNone(case("1/3")["excluded_by_price"])
        self.assertFalse(atg.network(p,y,[y])["excluded_by_price"])

    def test_code_group(self):
        p = [[0,0],[3,0],[0,4]]
        self.assertTrue(encloses(atg.code(p,[2]*3,[[0,0,0],[0,1,1],[1,0,1],[1,1,0]])["price_bits"],6))
        self.assertTrue(encloses(atg.code([[0,0],[2,0],[2,1],[0,1]],[2]*4,
                                          [[1,0,0,0],[0,1,1,1]])["price_bits"],3))
        self.assertEqual(atg.code(p,[2]*3,list(itertools.product([0,1],repeat=3)))["price_bits"],"0")
        for words in [[[0,0,0],[0,1,0],[1,0,0]],[[0,0,0]]*2,[[0,0,2]]]:
            with self.assertRaises(ValueError):
                atg.code(p,[2]*3,words)

    def test_random_cartesian_diagonals(self):
        rng = Random(1337)
        for _ in range(35):
            pts = [(rng.randrange(-4,5),rng.randrange(-4,5)) for _ in range(5)]
            words = [[a,a,b,b,b] for a,b in itertools.product([0,1],repeat=2)]
            res = atg.code(pts,[2]*5,words)
            # Independent formula, including degenerate triangles.
            ds = [atg.norm(atg.minus(pts[i],pts[j])) for i,j in [(0,1),(2,3),(3,4),(4,2)]]
            expected = atg.add(ds[0],atg.div(atg.add(*ds[1:]),2))
            self.assertTrue(encloses(res["price_bits"], sum(expected)/2))

    def test_log_enclosures(self):
        for k in range(-5,6):
            self.assertEqual(atg.log2(Q(2)**k),(k,k))
        lo, hi = atg.log2(3)
        self.assertTrue(1 < lo <= hi < 2)
        self.assertLess(hi-lo,Q(1,10**50))


class References(unittest.TestCase):
    def test_agent_entry(self):
        skill = source.ROOT / "SKILL.md"
        self.assertIn("name: mathforge",skill.read_text(encoding="utf8"))
        for doc in [skill,*skill.parent.glob("references/**/*.md")]:
            for name in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf8")):
                if not name.startswith("https://"):
                    self.assertTrue((doc.parent/name.split("#")[0]).exists(), name)

    def test_resolve_citations(self):
        refs = [p.read_text(encoding="utf8") for p in (source.ROOT/"references").glob("zh/atg-*.md")]
        seen = set()
        for key in source.FILES:
            marks = source.INDEX[key]
            for lab in re.findall(chr(96)+re.escape(key)+r" ([\w:.-]+)"+chr(96),"\n".join(refs)):
                hits = marks.get(lab, [])
                self.assertEqual(len(hits),1,(key,lab,hits))
                i,a,b = hits[0]
                self.assertTrue(1 <= a <= i <= b)
                seen.add((key,lab))
        self.assertIn(("ATG","thm:A3"),seen)
        self.assertIn(("SAC","thm:A3"),seen)
        print(f"{len(seen)} distinct qualified labels resolved")

    def test_retrieval_graph(self):
        from graphlib import TopologicalSorter
        nodes = source.cards("zh")
        en = source.cards("en")
        self.assertEqual(set(nodes), set(en))
        for k in nodes:
            self.assertCountEqual(en[k]["sources"],nodes[k]["sources"],k)
        graph = TopologicalSorter({k: row["background"] for k, row in nodes.items()})
        self.assertEqual(set(graph.static_order()), set(nodes))
        self.assertIn(dict(paper="ELL",label="ares:3.2"), nodes["A1"]["sources"])
        self.assertIn(dict(paper="ATG",label="thm:code-cut"), nodes["G4"]["sources"])
        self.assertTrue(all(row["scope"] and row["text"] for row in nodes.values()))
        json.dumps(nodes)

    def test_real_cli_examples(self):
        use = (source.ROOT/"references/atg-use.md").read_text(encoding="utf8")
        examples = re.findall(r"^'(.+)' \| python scripts/atg.py (\w+)$", use, re.M)
        self.assertCountEqual([cmd for _, cmd in examples], list(atg.ACTIONS))
        for s, command in examples:
            json.dumps(atg.ACTIONS[command](**json.loads(s)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
