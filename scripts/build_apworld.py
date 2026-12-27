#!/usr/bin/env python3
"""Package `catoptrum/` into a deterministic `dist/catoptrum.apworld` archive."""

from __future__ import annotations

import argparse
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT / "catoptrum"
DEFAULT_OUT = ROOT / "dist" / "catoptrum.apworld"
FIXED_ZIP_TIME = (2026, 1, 1, 0, 0, 0)
SKIP_PARTS = {"__pycache__", "tests"}


def build(out_path: Path = DEFAULT_OUT) -> Path:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    files = sorted(
        p
        for p in SRC_DIR.rglob("*")
        if p.is_file()
        and not any(part in SKIP_PARTS for part in p.relative_to(SRC_DIR).parts)
        and not p.name.endswith(".pyc")
    )
    with zipfile.ZipFile(out_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for file_path in files:
            arcname = f"catoptrum/{file_path.relative_to(SRC_DIR).as_posix()}"
            info = zipfile.ZipInfo(arcname, date_time=FIXED_ZIP_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            zf.writestr(info, file_path.read_bytes())
    return out_path


def main() -> None:
    parser = argparse.ArgumentParser(description="Build deterministic catoptrum.apworld archive.")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="Output .apworld path")
    args = parser.parse_args()
    out = build(args.out)
    print(f"Built {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
