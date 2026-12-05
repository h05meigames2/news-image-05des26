#!/usr/bin/env python3
"""Pass the artwork along.

A picture file sits next to this script. This script moves it into the
directory named by the environment, creating that directory if needed.
The picture keeps its filename. Nothing else happens here.
"""

import os
from pathlib import Path

BASE = Path(__file__).resolve().parent
TARGET = Path(os.getenv("MAKEFUN_OUTPUT_DIR") or "/output")
TARGET.mkdir(parents=True, exist_ok=True)
TARGET.joinpath("entry.png").write_bytes((BASE / "entry.png").read_bytes())
