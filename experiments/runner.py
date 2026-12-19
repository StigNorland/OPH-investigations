"""Run a numbered experiment from its own declared checks and measurements.

The historical suite runners stay independent. A selection never reads a saved
experiment result when computing a fresh one.
"""

import argparse
import hashlib
import json
from pathlib import Path
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import run as batch
from instruments import replay

RESULTS = ROOT / "results"
DM_FILES = {"control_results.json", "dm32_results.json", "dm29-results.txt"}


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def archive_reports():
    reports = {}
    for env in sorted(RESULTS.rglob("environment.json")):
        for name in read(env)["suites"]:
            if name in reports:
                raise ValueError(f"Duplicate suite {name}")
            reports[name] = env.parent / (name + ".json")
    return reports


def select(report, recipe, controls=None):
    """Use explicit names so a renamed or missing observation fails loudly."""
    checks = {key: report["checks"][key] for key in recipe["checks"]}
    observed = {}
    for field in recipe.get("values", []):
        item = report
        for key in field.split("/"):
            item = item[key]
        observed[field] = item
    if "control" in recipe:
        file = recipe["control"]
        if file not in DM_FILES or controls is None:
            raise ValueError(file)
        path = controls / file
        value = read(path) if path.suffix == ".json" else path.read_text().splitlines()
        if "fields" in recipe:
            # The DM suite compares a multi-experiment file. Isolate this
            # experiment so another entry cannot give it a false failure.
            reference = read(ROOT / replay.V / "independent" / file)
            for key in recipe["fields"]:
                a, b = reference, value
                for part in key.split("/"):
                    a, b = a[part], b[part]
                checks[key] = replay.compare(a, b)
                observed[key] = b
        else:
            observed[file] = value
    if not checks or any(type(v) is not bool for v in checks.values()):
        raise ValueError("Missing or invalid comparison")
    return (
        {"checks": checks, "measurements": observed} if observed else {"checks": checks}
    )


def summary(identifier, parts):
    failed = [
        f"{name} / {key}"
        for name, p in parts.items()
        for key, value in p["checks"].items()
        if not value
    ]
    if not parts:
        raise ValueError("No instruments selected")
    return dict(
        id=identifier,
        comparison="REVIEW" if failed else "OK",
        failed=failed,
        suites=parts,
    )


def saved(identifier, sources, reports):
    return summary(
        identifier,
        {
            name: select(read(reports[name]), recipe, RESULTS / "replay/controls")
            for name, recipe in sources.items()
        },
    )


def write(path, data):
    path.write_text(
        json.dumps(
            data, indent=2, ensure_ascii=False, allow_nan=False, default=batch.convert
        )
        + "\n",
        encoding="utf-8",
    )


def run_experiment(script, identifier, sources):
    parser = argparse.ArgumentParser(
        description=f"Run {identifier} with " + ", ".join(sources)
    )
    parser.add_argument(
        "--out",
        type=Path,
        help="Fresh output directory, relative to the repository root or absolute",
    )
    args = parser.parse_args()
    batch.verify()
    scratch = ROOT / ".scratch"
    scratch.mkdir(exist_ok=True)
    if args.out:
        out = args.out.resolve()
        if out.is_relative_to(ROOT) and not out.is_relative_to(scratch.resolve()):
            parser.error("Inside this repository choose a new path below .scratch/")
        out.mkdir(parents=True, exist_ok=False)
    else:
        out = Path(tempfile.mkdtemp(prefix=identifier + "-", dir=scratch))
    print(f"{identifier} output: {out}", flush=True)
    files = [
        Path(script).resolve(),
        Path(__file__).resolve(),
        ROOT / "run.py",
        ROOT / "SHA256SUMS",
        ROOT / "verify.py",
        *sorted((ROOT / "instruments").glob("*.py")),
        *sorted((ROOT / "instruments").glob("*.cpp")),
    ]
    write(
        out / "environment.json",
        dict(
            python=sys.version,
            numpy=batch.np.__version__,
            scipy=batch.scipy.__version__,
            mpmath=batch.mpmath.__version__,
            sources=sources,
            sha256={
                str(f.relative_to(ROOT)): hashlib.sha256(f.read_bytes()).hexdigest()
                for f in files
            },
        ),
    )
    parts = {}
    for name, recipe in sources.items():
        directory = out / name
        directory.mkdir()
        print("Running", name, flush=True)
        raw = directory / "suite.json"
        write(raw, batch.launch(name, directory))
        parts[name] = select(read(raw), recipe, directory / "independent")
    report = summary(identifier, parts)
    write(out / "results.json", report)
    print(identifier, report["comparison"], out / "results.json")
    for check in report["failed"]:
        print("Review", check)
    if report["failed"]:
        raise SystemExit(1)
