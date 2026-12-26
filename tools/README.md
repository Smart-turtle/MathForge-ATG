# Maintainer tools

## Build the two release archives

Run `python tools/package_release.py` with a clean, committed skill and demo. It reads the exact Git blobs from HEAD and writes the skill ZIP, the offline lab ZIP and `SHA256SUMS.txt` into `dist/`. Supply `--out` with a fresh directory for a second run. Paths, timestamps and file modes inside the archives are fixed. The script verifies archive contents and leaves publishing to the maintainer.

## Maintain the offline source map

For the existing version, run these from the repository root.

~~~sh
python skills/mathforge/scripts/atg_source.py --audit --fetch
python tools/reindex.py
~~~

The first command can download the 40 pinned source files from GitHub. The cache lives outside the project. The second only reads verified local files. It extracts uncommented single-line TeX labels, seeking the surrounding theorem-like environment or falling back to six preceding and twelve following lines, clipped to file bounds. Each row stores `[label_line, first_line, last_line]` with one-based inclusive positions. Repeated labels have multiple rows. A nearby range is a reading aid and can omit essential context. The extractor is a heuristic for this particular corpus.

When adopting a later revision, review upstream history, per-paper changes, independent corrections and implementation coverage. Update `revision`, `checked` and every affected path and SHA-256 digest in the manifest after checking the new bytes. Fetch the revised files into that revision's cache, review each changed statement and its hypotheses, then run `python tools/reindex.py --write`. This explicitly replaces the generated locator map. Recheck all linked ranges in both languages, example claims, card dependencies, counts and tests before publishing. Keep a record of material changes to the mathematics. A change to the manifest alone is insufficient.
