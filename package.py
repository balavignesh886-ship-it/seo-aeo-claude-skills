#!/usr/bin/env python3
"""package.py - zip each skill folder for upload to Claude.
Usage: python package.py [skills_dir=skills] [out_dir=dist]
Each zip holds one skill folder at its root, e.g. internal-linking.zip -> internal-linking/SKILL.md."""
import os
import sys
import zipfile


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "skills"
    out = sys.argv[2] if len(sys.argv) > 2 else "dist"
    os.makedirs(out, exist_ok=True)
    folders = sorted(d for d in os.listdir(root) if os.path.isfile(os.path.join(root, d, "SKILL.md")))
    for folder in folders:
        with zipfile.ZipFile(os.path.join(out, folder + ".zip"), "w", zipfile.ZIP_DEFLATED) as zf:
            for dirpath, dirnames, filenames in os.walk(os.path.join(root, folder)):
                dirnames[:] = [d for d in dirnames if d != "__pycache__"]
                for fn in sorted(filenames):
                    if not fn.endswith(".pyc"):
                        full = os.path.join(dirpath, fn)
                        zf.write(full, os.path.relpath(full, root))
    print(f"packed {len(folders)} skills into {os.path.abspath(out)}")


if __name__ == "__main__":
    main()
