#!/usr/bin/env python3

import os
import subprocess
import sys
from pathlib import Path

project_dir = Path(__file__).resolve().parent
requested_tasks = sys.argv[1:] or ["assembleDebug"]

if os.name == "nt":
    command = [str(project_dir / "gradlew.bat"), *requested_tasks]
else:
    command = ["sh", str(project_dir / "gradlew"), *requested_tasks]

sys.exit(subprocess.run(command, cwd=project_dir, check=False).returncode)
