"""Check an unpacked-source build without importing or executing its modules.

Run in a Git checkout with python operations/check_wheel.py dist/*.whl.
"""
from __future__ import annotations

import argparse
from pathlib import Path, PurePosixPath
import subprocess
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


def runtime_files() -> set[str]:
    """Derive the package roots independently of setuptools discovery."""
    result = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
    paths = {PurePosixPath(p) for p in result.decode().split("\0") if p}
    packages = {p.parts[0] for p in paths if len(p.parts) == 2 and p.name == "__init__.py"}
    return {
        str(path) for path in paths
        if path.parts[0] in packages and "tests" not in path.parts
        and (path.suffix == ".py" or path.match("curllm_core/tools/*/*.json")
             or path.match("functions/js/*.js") or path.match("pricing/templates/*.html"))
    }


def verify(wheel: Path, expected: set[str]) -> None:
    with ZipFile(wheel) as archive:
        files = {
            name for name in archive.namelist()
            if not name.partition("/")[0].endswith((".dist-info", ".data"))
        }
        missing = expected - files
        unexpected = files - expected
        changed = {name for name in files & expected
                   if archive.read(name) != (ROOT / name).read_bytes()}
    if missing or unexpected or changed:
        for label, paths in (("missing", missing), ("unexpected", unexpected), ("changed", changed)):
            for name in sorted(paths):
                print(f"{label} {name}")
        raise SystemExit(f"{wheel.name} failed distribution parity")
    print(f"{wheel.name} verified {len(expected)} runtime files")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("wheels", nargs="+", type=Path)
    expected = runtime_files()
    for wheel in parser.parse_args().wheels:
        verify(wheel, expected)


if __name__ == "__main__":
    main()
