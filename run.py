"""Run isolated research checks. python run.py --list"""

import argparse
import hashlib
import json
import os
import platform
import shutil
import subprocess
import sys
import tempfile
import traceback
from importlib.metadata import version
from pathlib import Path

from verify import verify

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)
for var in (
    "OPENBLAS_NUM_THREADS",
    "OMP_NUM_THREADS",
    "MKL_NUM_THREADS",
    "NUMEXPR_NUM_THREADS",
):
    os.environ[var] = "1"
os.environ["MPLBACKEND"] = "Agg"
os.environ["MPLCONFIGDIR"] = str(ROOT / ".scratch/mpl")
if not __debug__:
    raise SystemExit("Checks require assertions, disable Python optimization")
# Limit native thread pools before the first numerical import.
import mpmath  # noqa: E402
import numpy as np  # noqa: E402
import scipy  # noqa: E402

from instruments import replay  # noqa: E402

SUITES = dict(replay.CASES)
SUITES["structure"] = "Selected E302–337 SSV structural controls"
SUITES["scaling"] = "E202–205, E208–212, E214, E218, E222–223, E225 diagnostics"
SUITES["collisions"] = "E219–221 alternative charge-neutral wave collisions"
SUITES["bridge"] = "E101–111 SSV time and Hubbard tests"
SUITES["response"] = "E033b, E034–043 EM and protected excitation tests"
SUITES["waves"] = "E044–048, E053, E055–071 conditional tests"
SUITES["native"] = "E049–052, E054 and E072–074 historical local controls"
SUITES["fermions"] = "E018–019, E021–022 exact torus and radial diagnostics"
SUITES["geometry"] = "E001–009, E011–012 carrier and same-state controls"
SUITES["continuum"] = "E023–029, E031–033 threshold diagnostics"
SUITES["cube"] = "E009–010, E013–017 exact response"


def launch(key, directory):
    if key in replay.CASES:
        return replay.run(key, directory)
    from importlib import import_module

    return import_module("instruments." + key).run()


def convert(x):
    if isinstance(x, np.ndarray):
        return x.tolist()
    if isinstance(x, complex):
        return [x.real, x.imag]
    if isinstance(x, np.generic):
        return x.item()
    raise TypeError(str(type(x)))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("suite", nargs="*")
    p.add_argument("--list", action="store_true")
    p.add_argument(
        "--out", type=Path, help="New output directory, default .scratch/<random>"
    )
    a = p.parse_args()
    if a.list or not a.suite:
        for k, v in SUITES.items():
            print(k, v)
        return
    names = list(SUITES) if a.suite == ["all"] else list(dict.fromkeys(a.suite))
    if set(names) - SUITES.keys():
        p.error("Unknown suite. See --list")
    verify()
    Path(".scratch").mkdir(exist_ok=True)
    if a.out:
        if a.out.resolve().is_relative_to(
            ROOT / "archive"
        ) or a.out.resolve().is_relative_to(ROOT / ".git"):
            p.error("Choose an output directory outside the archive and Git metadata")
        a.out.mkdir(parents=True, exist_ok=False)
    out = (a.out or Path(tempfile.mkdtemp(dir=".scratch"))).resolve()
    print("Receipts:", out, flush=True)
    source_files = [
        Path(f)
        for f in (
            "run.py",
            "verify.py",
            "SHA256SUMS",
            "instruments/__init__.py",
            "instruments/replay.py",
        )
    ]
    if set(names) - replay.CASES.keys():
        source_files += sorted(
            set(Path("instruments").glob("*.py")) - set(source_files)
        )
    env = dict(
        suites=names,
        python=platform.python_version(),
        machine=platform.machine(),
        numpy=np.__version__,
        scipy=scipy.__version__,
        mpmath=mpmath.__version__,
        blas_threads_requested=1,
        sha256={
            str(f): hashlib.sha256(f.read_bytes()).hexdigest() for f in source_files
        },
    )
    env["matplotlib"] = version("matplotlib")
    if "field" in names and shutil.which("g++"):
        env["compiler"] = subprocess.check_output(
            ["g++", "--version"], text=True
        ).splitlines()[0]
        if Path("/proc/cpuinfo").exists():
            env["cpu"] = next(
                (
                    x.split(":", 1)[1].strip()
                    for x in Path("/proc/cpuinfo").read_text().splitlines()
                    if x.startswith("model name")
                ),
                "unknown",
            )
    (out / "environment.json").write_text(json.dumps(env, indent=2) + "\n")
    bad = []
    errors = []
    for key in names:
        dest = out / key
        dest.mkdir()
        print("Starting", key, flush=True)
        try:
            report = launch(key, dest)
            if not report["checks"] or not all(report["checks"].values()):
                bad.append(key)
            body = json.dumps(report, indent=2, default=convert, allow_nan=False)
        except Exception:
            errors.append(key)
            if key not in bad:
                bad.append(key)
            body = json.dumps({"error": traceback.format_exc()}, indent=2)
            traceback.print_exc()
        (out / (key + ".json")).write_text(body + "\n")
        print(key, "REVIEW" if key in bad else "OK", flush=True)
    if errors:
        print("Execution errors:", ", ".join(errors), file=sys.stderr)
        raise SystemExit(2)
    if bad:
        raise SystemExit("Review: " + ", ".join(bad))


if __name__ == "__main__":
    main()
