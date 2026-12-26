"""Package only the committed MathForge skill and static lab. No network or upload."""
import argparse
from hashlib import sha256
from pathlib import Path
import subprocess
import zipfile

ROOT = Path(__file__).resolve().parents[1]
NOTICE = b"""MathForge ATG - offline lab
Open index.html in a modern browser. The three calculators and quiz run locally.
The AI prompt buttons copy text. No model or API is bundled.
Original code, diagrams, problems and notes are distributed under MIT.
Attribution and mathematical sources:
https://github.com/Smart-turtle/MathForge-ATG/blob/main/skills/mathforge/NOTICE.md
"""


def git(*args):
    return subprocess.check_output(["git",*args],cwd=ROOT)


def build(out):
    commit = git("rev-parse","HEAD").decode().strip()
    files = git("ls-tree","-r","--name-only",commit,"skills/mathforge","docs","LICENSE").decode().splitlines()
    if git("status","--porcelain","--untracked-files=normal","--","skills/mathforge","docs","LICENSE"):
        raise ValueError("Commit or set aside changes to the packaged files first.")
    skill, lab = {}, {"MathForge-Lab/START.txt":NOTICE}
    for path in files:
        if path.endswith((".pyc",".env",".tex")) or "__pycache__" in path:
            raise ValueError("Unexpected artifact " + path)
        data = git("show",commit+":"+path)
        if path.startswith("skills/mathforge/"):
            skill[path.removeprefix("skills/")] = data
        elif path.startswith("docs/") and path!="docs/.nojekyll":
            lab["MathForge-Lab/"+path.removeprefix("docs/")] = data
        elif path=="LICENSE":
            lab["MathForge-Lab/LICENSE"] = data
    if (skill["mathforge/LICENSE"] != lab["MathForge-Lab/LICENSE"]
            or b"name: mathforge" not in skill["mathforge/SKILL.md"]
            or b"math.js" not in lab["MathForge-Lab/index.html"]):
        raise ValueError("Incomplete package")
    out.mkdir(parents=True,exist_ok=True)
    hashes=[]
    for name,items in [("mathforge-lab.zip",lab),("mathforge-skill.zip",skill)]:
        dest = out/name
        with zipfile.ZipFile(dest,"x") as archive:
            for entry,data in sorted(items.items()):
                info=zipfile.ZipInfo(entry)
                info.create_system=3
                info.external_attr=0o100644 << 16
                archive.writestr(info,data,compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
        with zipfile.ZipFile(dest) as archive:
            if archive.testzip() or any(archive.read(k)!=v for k,v in items.items()):
                raise ValueError("Archive verification failed")
        hashes.append(sha256(dest.read_bytes()).hexdigest()+"  "+name)
    with (out/"SHA256SUMS.txt").open("x",encoding="utf8",newline="\n") as stream:
        stream.write("\n".join(hashes)+"\n")
    print(commit)
    print(*hashes,sep="\n")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path,default=ROOT/"dist",help="Use a new or empty directory")
    options=p.parse_args()
    try:
        build(options.out)
    except (OSError,ValueError) as exc:
        p.error(str(exc))
