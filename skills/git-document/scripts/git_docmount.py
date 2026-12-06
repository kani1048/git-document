#!/usr/bin/env python3
"""Run the bundled git-docmount CLI without installing its Python package."""
import sys
from pathlib import Path

if sys.version_info < (3, 12):
    sys.exit("git-document requires Python 3.12 or later")

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from git_docmount.__main__ import main

if __name__ == "__main__":
    sys.exit(main())
