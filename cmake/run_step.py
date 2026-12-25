#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Run one step inside the stage.  Exit 77 (ctest SKIP) when a needed TeX tool is not installed.

usage: run_step.py STAGE OUT_DIR TOOLS CMD [ARGS...]     TOOLS = comma list of programs, or '-'"""
import os
import shutil
import subprocess
import sys

stage, out, tools, *cmd = sys.argv[1:]
if tools != "-":
    missing = [t for t in tools.split(",") if shutil.which(t) is None]
    if missing:
        print("SKIP: tool(s) not installed: " + " ".join(missing))
        sys.exit(77)
tmp = os.path.join(out, "tmp")
os.makedirs(tmp, exist_ok=True)
env = dict(os.environ, APAX_TEST_OUT=os.path.join(out, "tests"), TMPDIR=tmp)
sys.exit(subprocess.run(cmd, cwd=stage, env=env).returncode)
