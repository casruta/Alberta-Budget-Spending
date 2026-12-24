"""Fail when a data file differs from the version Casper approved.

python .github/scripts/check_data.py             compare with the approved list
python .github/scripts/check_data.py --approve   record the current files

The list stores Git's own content IDs, so Windows line endings do not matter.
It reads staged files: run `git add` on changed data before either command.
"""
import subprocess
import sys
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[2]
APPROVED = ROOT / ".github" / "approved-data.txt"
# These are data wherever they are.
ALWAYS = {".csv", ".tsv", ".xls", ".xlsx", ".parquet", ".pdf", ".tmdl", ".zip"}
# These are data only inside a folder with one of these names.
IN_FOLDERS = {".json", ".txt"}
FOLDERS = {"data", "clean data", "research", "fixtures"}


def is_data(name):
    path = PurePosixPath(name)
    suffix = path.suffix.lower()
    parents = {part.lower() for part in path.parts[:-1]}
    return suffix in ALWAYS or (suffix in IN_FOLDERS and bool(parents & FOLDERS))


def current():
    listing = subprocess.run(
        ["git", "ls-files", "--stage", "-z"], cwd=ROOT, check=True, capture_output=True
    ).stdout.decode("utf-8")
    files = {}
    for entry in filter(None, listing.split("\0")):
        details, name = entry.split("\t", 1)
        if is_data(name):
            files[name] = details.split()[1]
    return files


def approved():
    lines = APPROVED.read_text(encoding="utf-8").splitlines()
    return {name: content for content, name in (line.split("  ", 1) for line in lines if line)}


def main():
    files = current()
    if sys.argv[1:] == ["--approve"]:
        text = "".join(f"{files[name]}  {name}\n" for name in sorted(files))
        APPROVED.write_text(text, encoding="utf-8", newline="\n")
        print(f"Recorded {len(files)} approved data files.")
        return 0
    if sys.argv[1:]:
        print(__doc__)
        return 2
    known = approved()
    problems = [f"Changed: {n}" for n in sorted(files.keys() & known.keys()) if files[n] != known[n]]
    problems += [f"Added: {n}" for n in sorted(files.keys() - known.keys())]
    problems += [f"Removed: {n}" for n in sorted(known.keys() - files.keys())]
    if problems:
        print("\n".join(problems))
        print("\nThese data files differ from the approved versions. Casper needs to approve the change.")
        print("After that, run: python .github/scripts/check_data.py --approve")
        return 1
    print(f"All {len(files)} data files match the approved versions.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
