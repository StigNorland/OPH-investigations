"""Run archive sources in clean directories, without copying saved results."""

import csv
import json
import math
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

A = Path("archive")
AUD = A / "audit"
V = AUD / "verification-evidence"
G = A / "gravity"
B = A / "bridge"
S = A / "ssv"
CASES = {
    "clock": "E079",
    "bound": "E030",
    "packet": "E020 corrected",
    "mirror": "E020 opposite hopping",
    "slab": "E115",
    "audit": "E001, E018–020, E022 independent controls",
    "dm": "E201–232 selected independent controls, E115",
    "bridge12": "E112",
    "bridge13": "E113",
    "bridge14": "E114",
    "history": "E430, E434–439",
    "screen": "E332",
    "circular": "E501",
    "direction": "E502",
    "field": "E503",
    "steering": "E504",
    "write": "E505",
}
PACKAGES = {
    "bridge12": (B / "SSV_OPH_Experiment_12", "experiment12 hubbard12"),
    "bridge13": (B / "SSV_OPH_Experiment_13", "run"),
    "bridge14": (B / "SSV_OPH_Experiment_14", "run controls geometry chord"),
    "history": (
        V / "history",
        " ".join(
            "SSV_Experiment_" + n
            for n in "30 34 34_checks 34_shape 35 36 37 38 39".split()
        ),
    ),
    "screen": (V / "screen32", "replay"),
    "circular": (S / "SSV-Circular-Motion", "SSV-Circular-Motion"),
    "direction": (S / "SSV-Directional-Memory", "direction"),
    "field": (S / "SSV-Field-Inertia", "run analyze"),
    "steering": (
        S / "SSV-Steering-Experiment",
        "steering/steering steering/release_check bench/bench",
    ),
    "write": (S / "SSV-Write-Energy", "clocks test_write drive bench_write"),
}


def sources(path, d):
    for ext in ("*.py", "*.cpp"):
        for f in path.rglob(ext):
            target = d / f.relative_to(path)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(f, target)


def compare(a, b):
    """Recursive comparison. CSV strings may be numbers."""
    if isinstance(a, dict):
        return (
            isinstance(b, dict)
            and a.keys() == b.keys()
            and all(compare(a[k], b[k]) for k in a)
        )
    if isinstance(a, list):
        return (
            isinstance(b, list)
            and len(a) == len(b)
            and all(compare(x, y) for x, y in zip(a, b))
        )
    if a == b:
        return True
    try:
        x, y = float(a), float(b)
        return math.isclose(x, y, abs_tol=1e-8, rel_tol=1e-6)
    except (TypeError, ValueError):
        return False


def data(path):
    if path.suffix == ".json":
        return json.loads(path.read_text())
    with path.open() as f:
        return list(csv.reader(f))


def run(key, d):
    out = {"scope": CASES[key], "checks": {}}
    c = out["checks"]

    def execute(name, **kw):
        log = d / (name.replace("/", "_") + kw.get("SSV_N", "") + ".log")
        with log.open("w") as f, log.with_suffix(".err").open("w") as e:
            code = subprocess.call(
                [sys.executable, name + ".py"],
                cwd=d,
                env={**os.environ, **kw},
                stdout=f,
                stderr=e,
            )
        if code:
            raise RuntimeError(
                name + " failed: " + log.with_suffix(".err").read_text()[-1200:]
            )
        return log.read_text()

    if key in PACKAGES:
        root, sequence = PACKAGES[key]
        sources(root, d)
        for name in sequence.split():
            if key == "screen":
                for n in ("5", "7", "9"):
                    execute(name, SSV_N=n)
            else:
                execute(name)
        for f in sorted(root.rglob("*")):
            if f.suffix not in (".csv", ".json"):
                continue
            name = str(f.relative_to(root))
            if key == "steering" and name == "bench/trial_sheet.csv":
                out["excluded_blank_template"] = name
                continue
            x, y = data(f), data(d / name)
            if key == "bridge14" and name in ("results.json", "controls.json"):
                for left, right in zip(x, y):
                    if "tail" not in left and right.get("tail") == 130:
                        del right["tail"]
                    if "start_deg" not in left and right.get("start_deg") == 0:
                        del right["start_deg"]
                out["schema_note"] = (
                    "Ignored extra start_deg=0 and tail=130 fields absent from reference."
                )
            c[name] = compare(x, y)
            if not c[name] and key == "bridge12":
                if name == "trace_frozen.csv":
                    out["frozen_pair_max_error"] = max(
                        abs(float(a[1]) - float(b[1])) for a, b in zip(x[1:], y[1:])
                    )
                if name == "results.json":
                    out["frozen_pair_end_baseline_and_fresh"] = [
                        item["runs"]["frozen"]["pair_end"] for item in [x, y]
                    ]
                    out["mass_baseline_and_fresh"] = [
                        item["lattice_mass"] for item in [x, y]
                    ]
        if key == "history":
            c["E439 assertions"] = (
                "ALL_ASSERTIONS_PASSED" in (d / "SSV_Experiment_39.log").read_text()
            )
            c["E438 log"] = compare(
                (root / "H38.log").read_text().split(),
                (d / "SSV_Experiment_38.log").read_text().split(),
            )
        out["programs"] = sequence.split()
    elif key == "clock":
        root = AUD / "oph-stationary-field-replay"
        sources(root, d)
        obj = json.loads(execute("run"))
        out["observed"] = obj
        c["internal"] = obj["checks_passed"]
        c["saved results"] = compare(data(root / "results.json"), obj)
    elif key == "bound":
        sources(G, d)
        log = execute("oph30_verify")
        out["log"] = log.splitlines()
        c["enclosure below unity"] = float(log.split("overall enclosure <= ")[1]) < 1
    elif key in ("packet", "mirror", "audit", "slab"):
        f = {
            "packet": G / "OPH_Repairs_12_20_22.md",
            "audit": G / "OPH_Gravity_Red_Team.md",
            "slab": B / "SSV_OPH_Experiment_15.md",
        }["packet" if key == "mirror" else key]
        (code,) = re.findall(r"```python\n(.*?)\n```", f.read_text(), re.S)
        code = code.replace("/workspace/scratch/1ae93c7503a8/", "")
        if key in ("packet", "mirror"):
            # The Markdown export contains a second, malformed copy of u.
            broken = "u=1.14226676')])\n"
            assert code.count(broken) == 1 and broken + "u=1.14226676\n" in code
            code = code.replace(broken, "")
        if key == "mirror":
            assert code.count("v=1j*pauli[j]/2") == 1
            code = code.replace("v=1j*pauli[j]/2", "v=-1j*pauli[j]/2")
        (d / "embedded.py").write_text(code + "\n")
        log = execute("embedded")
        if key == "slab":
            rows = [line.split() for line in log.splitlines()]
            out["observed"] = rows
            c["eight stiffnesses"] = (
                len(rows) == 8 and max(float(row[-1]) for row in rows) < 2e-5
            )
        elif key == "mirror":
            obj = data(d / "repair20_results.json")
            out["observed"] = obj
            phases = [
                0,
                0.0402484,
                0.07694675,
                0.14328388,
                0.20097526,
                0,
                0.00504774,
                0.01189119,
                0.02939757,
                0.05193956,
            ]
            echoes = [1, 0.99746, 0.99033, 0.96593, 0.92971]
            weights = [
                1,
                0.9881,
                0.9663,
                0.9297,
                0.8867,
                1,
                0.9982,
                0.9934,
                0.9776,
                0.9567,
            ]
            c["historical phases"] = (
                all(abs(r["phase"] - x) < 1e-8 for r, x in zip(obj["rows"], phases))
                and len(obj["rows"]) == 10
            )
            c["historical weights"] = all(
                abs(r["bound_weight"] - x) < 0.000051
                for r, x in zip(obj["rows"], weights)
            )
            c["historical far echo"] = all(
                abs(r["echo"] - x) < 0.0000051 for r, x in zip(obj["rows"][5:], echoes)
            )
            c["projection"] = max(obj["projection_residuals"]) < 1e-9
        elif key == "packet":
            obj = data(d / "repair20_results.json")
            out["observed"] = obj
            ref = json.loads(
                re.search(r"(?s)## Full rerun output.*?(\{.*\})", f.read_text())[1]
            )
            c["all finite rows"] = compare(ref["rows"], obj["rows"])
            c["rank"] = ref["channel_rank"] == obj["channel_rank"]
            a, b = [r for r in obj["rows"] if r["t"] == 2]
            c["phase"] = abs(a["phase"] - b["phase"] - 0.11666169) < 1e-8
            c["weight"] = (
                abs(100 * (b["bound_weight"] - a["bound_weight"]) - 4.94696466) < 1e-7
            )
        else:
            obj = data(d / "redteam_results.json")
            out["observed"] = obj
            out["observed"] = obj
            c["origin"] = abs(obj["radial_3"]["origin_weight"] - 0.999633856114) < 1e-10
            c["entropy"] = abs(obj["arithmetic"]["entropy"] - 2.422812) < 5e-7
            c["exchange"] = abs(obj["exchange_norms"]["8"] - 0.002049573748) < 1e-11
            c["pair"] = abs(obj["two_body_top"][0] - 3.324417683346) < 1e-10
            c["sixth"] = all(
                max(abs(x - y) for x, y in zip(z["real"], [0] * 6 + [z["expected"]]))
                < 1e-10
                for z in obj["sixth_moment"].values()
            )
    elif key == "dm":
        root = V / "independent"
        sources(root, d / "independent")
        for script, name in [
            ("verify_controls", "control_results.json"),
            ("verify_dm32", "dm32_results.json"),
            ("verify_dm29", "dm29-results.txt"),
        ]:
            log = execute("independent/" + script)
            (d / "independent" / name).write_text(log)
            if name.endswith("json"):
                c[name] = compare(data(root / name), json.loads(log))
            else:
                c[name] = compare((root / name).read_text().split(), log.split())
        sources(AUD / "oph-dm32-bond-probe", d)
        pair = json.loads(execute("check_bond_probe"))
        c["bond"] = compare(data(AUD / "oph-dm32-bond-probe/results.json"), pair)
        out["bond_probe"] = pair
        out["curvature_ratio"] = (
            pair[0]["lowest_positive_curvature"] / pair[1]["lowest_positive_curvature"]
        )
        # Only compare fresh DM outputs. The rest of check_results reads unrelated archived data.
        checks = (V / "check_results.py").read_text().split("stages=load")[0]
        (d / "dm_checks.py").write_text(checks)
        execute("dm_checks")
        c["archived DM thresholds"] = True
    return out
