#!/usr/bin/env python3
"""Compile existing hand-written StudyForge TeX files with XeLaTeX.

This helper intentionally does not create or edit .tex files.
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workdir", required=True, type=Path, help="Directory containing TeX files")
    parser.add_argument("--tex", required=True, nargs="+", help="TeX file names to compile")
    parser.add_argument("--runs", type=int, default=2, help="XeLaTeX runs per file")
    parser.add_argument("--pdfdir", type=Path, help="Optional directory to receive compiled PDFs")
    return parser.parse_args()


def ensure_inputs(workdir: Path, tex_files: list[str]) -> None:
    if not workdir.is_dir():
        raise SystemExit(f"workdir does not exist or is not a directory: {workdir}")
    for name in tex_files:
        path = workdir / name
        if path.suffix.lower() != ".tex":
            raise SystemExit(f"refusing to compile non-TeX input: {name}")
        if not path.is_file():
            raise SystemExit(f"TeX file not found: {path}")


def compile_file(workdir: Path, tex_name: str, runs: int) -> None:
    for index in range(runs):
        cmd = [
            "xelatex",
            "-interaction=nonstopmode",
            "-halt-on-error",
            tex_name,
        ]
        print(f"[compile] {tex_name} run {index + 1}/{runs}")
        completed = subprocess.run(cmd, cwd=workdir, text=True)
        if completed.returncode != 0:
            raise SystemExit(f"XeLaTeX failed for {tex_name} on run {index + 1}")


def copy_pdf(workdir: Path, tex_name: str, pdfdir: Path | None) -> None:
    pdf_path = workdir / (Path(tex_name).stem + ".pdf")
    if not pdf_path.is_file():
        raise SystemExit(f"expected PDF was not produced: {pdf_path}")
    if pdfdir is None:
        return
    pdfdir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(pdf_path, pdfdir / pdf_path.name)
    print(f"[pdf] {pdfdir / pdf_path.name}")


def main() -> int:
    args = parse_args()
    workdir = args.workdir.resolve()
    ensure_inputs(workdir, args.tex)
    if args.runs < 1:
        raise SystemExit("--runs must be at least 1")
    for tex_name in args.tex:
        compile_file(workdir, tex_name, args.runs)
        copy_pdf(workdir, tex_name, args.pdfdir.resolve() if args.pdfdir else None)
    return 0


if __name__ == "__main__":
    sys.exit(main())
