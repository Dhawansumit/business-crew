#!/usr/bin/env python3
"""Copy the shared toolkit (skills/biz), tests, licence and CI from this hub into the other Business Crew repos.

    python3 scripts/sync.py          # copy
    python3 scripts/sync.py --check  # exit 1 if any repo has drifted
"""
import filecmp
import os
import shutil
import sys

HUB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(HUB)
REPOS = ["business-crew-validate", "business-crew-sell", "business-crew-fund"]
SHARED = [os.path.join("skills", "biz"), "tests", "LICENSE", os.path.join(".github", "workflows", "tests.yml")]
IGNORE = shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store")


def differs(a, b):
    if os.path.isfile(a):
        return not (os.path.isfile(b) and filecmp.cmp(a, b, shallow=False))
    if not os.path.isdir(b):
        return True

    def walk(c, top):
        extra_ok = os.path.basename(top) == "tests"
        if c.left_only or (c.right_only and not extra_ok) or c.diff_files or c.funny_files:
            return True
        return any(walk(s, os.path.join(top, n)) for n, s in c.subdirs.items())
    return walk(filecmp.dircmp(a, b, ignore=["__pycache__", ".DS_Store"]), a)


def main():
    check = "--check" in sys.argv
    drift = False
    for repo in REPOS:
        dest = os.path.join(ROOT, repo)
        if not os.path.isdir(dest):
            continue
        for rel in SHARED:
            src, dst = os.path.join(HUB, rel), os.path.join(dest, rel)
            if not os.path.exists(src) or not differs(src, dst):
                continue
            drift = True
            if check:
                print(f"DRIFT  {repo}/{rel}")
                continue
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            if os.path.isdir(src) and rel == "tests":
                shutil.copytree(src, dst, ignore=IGNORE, dirs_exist_ok=True)
            elif os.path.isdir(src):
                shutil.rmtree(dst, ignore_errors=True)
                shutil.copytree(src, dst, ignore=IGNORE)
            else:
                shutil.copy2(src, dst)
            print(f"synced {repo}/{rel}")
    if check:
        print("all repos in sync" if not drift else "run scripts/sync.py to fix")
        return 1 if drift else 0
    print("done" if drift else "already in sync")
    return 0


if __name__ == "__main__":
    sys.exit(main())
