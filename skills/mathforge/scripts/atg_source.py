"""MathForge's offline topic and citation index. Network access is opt-in."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import sys
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
REF = ROOT / "references"
CACHE = Path(os.environ.get("MATHFORGE_CACHE", Path.home()/".cache"/"mathforge")).expanduser()
SPEC = json.loads((REF/"atg-sources.json").read_text(encoding="utf8"))
REV = SPEC["revision"]
FILES = SPEC["files"]
INDEX = json.loads((REF/"locators.json").read_text(encoding="utf8"))
BACKGROUND = {
    "G2": ["G1"], "G3": ["G2"], "G4": ["G2"], "G5": ["G2"], "G6": ["G2"],
    "R2": ["R1"], "R3": ["R1"], "R4": ["M4"],
    "M1": ["G2"], "M2": ["G2"], "M3": ["G2"], "M4": ["M2"], "M5": ["M1"],
    "A2": ["A1"], "A3": ["A2"], "A4": ["A3"], "A5": ["A3"], "A6": ["M2"],
    "W1": ["A1"], "W2": ["W1"], "W3": ["A2"], "H1": ["A3"], "H2": ["A1"],
}


def load(key, fetch=False):
    remote, digest = FILES[key]
    path = CACHE / REV / (key + Path(remote).suffix)
    if path.is_file():
        data = path.read_bytes()
    elif fetch:
        with urlopen(f"https://raw.githubusercontent.com/openai/math/{REV}/{remote}", timeout=35) as r:
            data = r.read(10_000_000)
        if sha256(data).hexdigest() == digest:
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as out:
                out.write(data)
    else:
        raise ValueError(f"No cached text for {key}. Add --fetch to request the pinned file.")
    if sha256(data).hexdigest() != digest:
        raise ValueError(f"Digest mismatch for {key}. Check the file at {path} before proceeding.")
    return data.decode("utf8").splitlines()


def link(key, start=None, end=None):
    url = f"https://github.com/openai/math/blob/{REV}/{FILES[key][0]}"
    return url if start is None else f"{url}#L{start}-L{end}"


def cards(lang="en"):
    result = {}
    for path in sorted((REF / lang).glob("atg-*.md")):
        scope, *sections = re.split(r"(?m)^## ", path.read_text(encoding="utf8"))
        for section in sections:
            title, _, body = section.partition("\n")
            code, _, name = title.partition(" ")
            if not re.fullmatch(r"[A-Z]\d+", code):
                continue
            if code in result:
                raise ValueError("Duplicate card " + code)
            sources = []
            for paper, label in re.findall(r"\x60([A-Z]+(?:-[a-z]+)?) ([\w:.-]+)\x60", body):
                if len(INDEX[paper].get(label, [])) != 1:
                    raise ValueError(f"Ambiguous or missing reference {paper} {label}")
                ref = dict(paper=paper, label=label)
                if ref not in sources:
                    sources.append(ref)
            result[code] = dict(id=code, title=name, file=str(path.relative_to(REF).as_posix()),
                                sources=sources, background=BACKGROUND.get(code, []),
                                scope=scope.partition("\n")[2].strip(), text=body.strip())
    return result


def excerpt(key, lines, a, b):
    if not 1 <= a <= b <= len(lines):
        raise ValueError("Invalid line range")
    for i in range(a-1, b):
        print(f"{i+1:5} {lines[i]}")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("paper", nargs="?")
    p.add_argument("label", nargs="?")
    g = p.add_mutually_exclusive_group()
    g.add_argument("--find", help="Literal search in a source file")
    g.add_argument("--lines", help="Inclusive range, e.g. 935-953")
    g.add_argument("--audit", action="store_true", help="Verify cached text and label positions")
    g.add_argument("--card", nargs="*", metavar="ID", help="List or read topic cards")
    p.add_argument("--lang", choices=["en","zh"], default="en")
    p.add_argument("--json", action="store_true", help="Return cards as JSON")
    p.add_argument("--fetch", action="store_true", help="Download missing pinned files")
    p.add_argument("--limit", type=int, default=24)
    a = p.parse_args()
    if a.card is not None:
        if a.paper or a.label or a.fetch:
            p.error("Use --card independently of source lookup.")
        index = cards(a.lang)
        rows = []
        for code in a.card or index:
            if code not in index:
                p.error("Unknown card. See --card for IDs.")
            item = dict(index[code])
            if not a.card:
                item.pop("text")
                item.pop("scope")
            rows.append(item)
        if a.json:
            print(json.dumps(dict(checked=SPEC["checked"], revision=REV, cards=rows), ensure_ascii=False))
        else:
            for row in rows:
                print(row["id"], row["title"], row["file"], "←", ",".join(row["background"]) or "—")
                if a.card:
                    print(row["scope"], row["text"], "", sep="\n\n")
        return
    if a.json or a.limit < 1 or (a.label and (a.find or a.lines or a.audit)):
        p.error("Use --json with --card, a positive limit, and only one lookup mode.")
    if a.paper and a.paper not in FILES:
        p.error("Unknown paper. Omit arguments to list keys.")
    if a.audit:
        count = 0
        keys = [a.paper] if a.paper else list(FILES)
        for key in keys:
            lines = load(key, a.fetch)
            for lab, hits in INDEX[key].items():
                for i, start, end in hits:
                    if not 1 <= start <= i <= end <= len(lines) or "\\label{"+lab+"}" not in lines[i-1]:
                        raise ValueError(f"Bad locator {key} {lab}")
                    count += 1
        print(f"{len(keys)} files OK, {count} label occurrences, revision {REV}")
        return
    key = a.paper
    if not key:
        if a.lines or a.find or a.fetch:
            p.error("Specify a paper or --audit.")
        print(SPEC["checked"], REV)
        for k, (remote, _) in FILES.items():
            print(k, remote)
        return
    if a.label:
        hits = INDEX[key].get(a.label, [])
        if len(hits) != 1:
            p.error(f"Expected one label, got {len(hits)}. Try --find or --lines.")
        _, lo, hi = hits[0]
        print(link(key, lo, hi))
        if a.fetch or (CACHE/REV/(key+Path(FILES[key][0]).suffix)).exists():
            excerpt(key, load(key, a.fetch), lo, hi)
        else:
            print("Location only. Use --fetch to read the source.")
    elif a.lines:
        lo, hi = map(int, a.lines.split("-"))
        print(link(key, lo, hi))
        excerpt(key, load(key, a.fetch), lo, hi)
    elif a.find:
        hits = [(i+1,line.strip()) for i,line in enumerate(load(key,a.fetch))
                if a.find.casefold() in line.casefold()]
        print(f"{key}: {len(hits)} lines")
        for i,line in hits[:a.limit]:
            print(i,line[:280])
        return int(not hits)
    else:
        print(link(key))
        if a.fetch or key.isdigit() and (CACHE/REV/(key+".md")).exists():
            lines = load(key,a.fetch)
            if key.isdigit():
                excerpt(key,lines,1,len(lines))
        for lab, hits in INDEX[key].items():
            for i, _, _ in hits:
                print(f"{i:5} {lab}")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        sys.exit(main())
    except (OSError, ValueError) as exc:
        sys.exit(str(exc))
