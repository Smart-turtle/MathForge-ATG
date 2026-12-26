"""Export prompts, validate this open benchmark, or grade JSONL choices. Python 3.10+."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
SITE = ROOT.parent / "docs" / "quiz.js"
LETTERS = "ABCD"
LANGS = {"en", "zh"}


def records(path):
    rows = {}
    for n, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except ValueError as exc:
            raise ValueError(f"{path.name} line {n}: {exc}") from exc
        if not isinstance(row, dict) or not isinstance(row.get("id"), str):
            raise ValueError(f"{path.name} line {n}: expected object with string id")
        qid = row["id"]
        if qid in rows:
            raise ValueError(f"{path.name} line {n}: duplicate id {qid}")
        rows[qid] = row
    return rows


def bilingual(row):
    return isinstance(row, dict) and set(row) == LANGS and all(
        isinstance(x, str) and x.strip() for x in row.values())


def read_questions():
    questions = records(ROOT / "questions.jsonl")
    if not questions:
        raise ValueError("Empty benchmark")
    for k, q in questions.items():
        choices = q.get("choices", [])
        if (not re.fullmatch(r"MF[0-9]{2,}", k)
                or set(q) != {"id", "topic", "question", "choices"}
                or not isinstance(q.get("topic"), str) or not q["topic"].strip()
                or not bilingual(q.get("question")) or len(choices) != 4
                or not all(bilingual(t) for t in choices)
                or any(len({opt[lang] for opt in choices}) != 4 for lang in LANGS)):
            raise ValueError(f"Invalid question {k}")
    return questions


def read_key(questions):
    key = records(ROOT / "answers.jsonl")
    if key.keys() != questions.keys():
        raise ValueError("Question and answer IDs differ")
    for k, row in key.items():
        if (row.get("answer") not in tuple(LETTERS) or not bilingual(row.get("reason"))
                or not isinstance(row.get("card"), str) or not row["card"]):
            raise ValueError(f"Invalid answer {k}")
    return key


def export(questions, lang):
    for q in questions.values():
        lines = [q["question"][lang]]
        lines.extend(f"{a}. {choice[lang]}" for a, choice in zip(LETTERS, q["choices"]))
        ending = ("Choose one letter. Give a short argument and check assumptions."
                  if lang == "en" else "单选。给出选项、简短推导和前提核对。")
        yield dict(id=q["id"], prompt="\n".join(lines + [ending]))


def grade(questions, key, predictions):
    unknown = predictions.keys() - questions.keys()
    if unknown:
        raise ValueError("Unknown IDs: " + ", ".join(sorted(unknown)))
    correct, totals = Counter(), Counter()
    missed, wrong = [], []
    for k, q in questions.items():
        topic = q["topic"]
        totals[topic] += 1
        if k not in predictions:
            missed.append(k)
            continue
        answer = predictions[k].get("answer")
        if not isinstance(answer, str) or answer.strip().upper() not in tuple(LETTERS):
            raise ValueError(f"{k}: expected a single letter A, B, C or D")
        if answer.strip().upper() == key[k]["answer"]:
            correct[topic] += 1
        else:
            wrong.append(k)
    return dict(correct=sum(correct.values()), total=len(questions),
                by_topic={k: [correct[k], v] for k, v in sorted(totals.items())},
                wrong=wrong, missing=missed, metric="choice only")


def bundle(questions, key):
    rows = [{**q, **key[k]} for k, q in questions.items()]
    return ("// Generated from benchmark/*.jsonl by benchmark/run.py build-site\n"
            + "window.MATHFORGE_QUIZ = " + json.dumps(rows, ensure_ascii=False,
                                                       separators=(",", ":")) + ";\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    out = commands.add_parser("export", help="Emit prompt-only JSONL")
    out.add_argument("--lang", choices=sorted(LANGS), default="en")
    out.add_argument("--out", type=Path, help="Write to a new UTF-8 file")
    score = commands.add_parser("grade", help="Score a file of {id, answer} JSON lines")
    score.add_argument("predictions", type=Path)
    commands.add_parser("build-site", help="Regenerate the local quiz bundle")
    commands.add_parser("check", help="Validate the data, references and quiz bundle")
    args = parser.parse_args()
    qs = read_questions()
    if args.command == "export":
        body = "".join(json.dumps(p, ensure_ascii=False)+"\n" for p in export(qs, args.lang))
        if args.out:
            with args.out.open("x", encoding="utf8", newline="\n") as out:
                out.write(body)
        else:
            sys.stdout.write(body)
        return
    key = read_key(qs)
    if args.command == "grade":
        print(json.dumps(grade(qs, key, records(args.predictions)), indent=2))
        return
    generated = bundle(qs, key)
    if args.command == "build-site":
        SITE.write_text(generated, encoding="utf8", newline="\n")
        return
    if not SITE.exists() or SITE.read_text(encoding="utf8") != generated:
        raise ValueError("Stale quiz bundle. Run python benchmark/run.py build-site")
    sys.path.insert(0, str(ROOT.parent/"skills/mathforge/scripts"))
    import atg_source
    for lang in LANGS:
        cards = set(atg_source.cards(lang)) | {"research"}
        for row in key.values():
            if row["card"] not in cards:
                raise ValueError(f"Unknown {lang} card for {row['id']}")
    print(f"{len(qs)} questions, {len(set(q['topic'] for q in qs.values()))} topics, "
          "English and Chinese cards and browser data OK")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf8")
    try:
        main()
    except (ValueError, OSError) as err:
        sys.exit(str(err))
