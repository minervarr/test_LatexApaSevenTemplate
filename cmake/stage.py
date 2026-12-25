#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Assemble the three sibling repositories into ONE working tree (the layout of the original
single repository) under a build folder, so the original tools (tests/run.py, latexmkrc, Makefile,
scripts/) work unchanged.  Nothing is nested in the repositories: the stage lives in the build dir.

usage: stage.py STAGE_DIR SRC_DIR DOC_DIR TEST_DIR
Files are copied over the stage (never deleted), so build outputs inside the stage survive."""
import os
import shutil
import sys

stage, *repos = sys.argv[1:5]
os.makedirs(stage, exist_ok=True)
skip = {".git", "build", "dist", "cmake", "CMakeLists.txt", ".gitignore"}
for repo in repos:
    if not os.path.isdir(repo):
        continue
    for name in sorted(os.listdir(repo)):
        if name in skip:
            continue
        s, d = os.path.join(repo, name), os.path.join(stage, name)
        if os.path.isdir(s):
            shutil.copytree(s, d, dirs_exist_ok=True, copy_function=shutil.copy2)
        else:
            shutil.copy2(s, d)
# The united-tree Makefile (all original targets: test, lint, examples, dist, status...) replaces the
# trimmed Makefile of src_ inside the stage only; src_ keeps just build/install/uninstall/clean/package.
shutil.copy2(os.path.join(os.path.dirname(os.path.abspath(__file__)), "stage.Makefile"),
             os.path.join(stage, "Makefile"))
print("stage ready:", stage)
