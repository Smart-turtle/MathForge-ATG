"""Rebuild the offline map deterministically from verified, cached source files."""
import argparse
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/"skills/mathforge/scripts"))
import atg_source as src

LABEL = re.compile(r"\\label\{([^{}]+)\}")
START = re.compile(r"\\begin\{(theorem|thm|lemma|proposition|definition|mainthm|headline|corollary|remark|example|conjecture|claim|lem|prop|defn|cor)\*?\}")


def bounds(lines, i):
    for j in range(i, max(-1, i-8), -1):
        match = START.search(lines[j])
        if match:
            closing = match[0].replace("begin", "end")
            for k in range(j, len(lines)):
                if closing in lines[k]:
                    if k >= i:
                        return j, k
                    break
            break
        if re.search(r"\\(?:end\{|(?:sub)*section\{)", lines[j]):
            break
    return max(i-6, 0), min(i+12, len(lines)-1)


def collect(lines):
    result = {}
    for i, line in enumerate(lines):
        for lab in LABEL.findall(re.split(r"(?<!\\)%", line, maxsplit=1)[0]):
            first, last = bounds(lines,i)
            result.setdefault(lab, []).append([i+1,first+1,last+1])
    return result


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--write",action="store_true",help="Replace the derived map after review")
    opt = args.parse_args()
    data = {key:collect(src.load(key)) for key in src.FILES}
    path = src.REF/"locators.json"
    text = json.dumps(data,ensure_ascii=False,separators=(",",":"))+"\n"
    if opt.write:
        path.write_text(text, encoding="utf8", newline="\n")
    if data != json.loads(path.read_text(encoding="utf8")):
        sys.exit("Map differs. Check the source changes before regenerating.")
    count = sum(len(rows) for group in data.values() for rows in group.values())
    print(f"{len(data)} files, {count} occurrences. Locator map reproduced.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError,OSError) as error:
        sys.exit(str(error))
