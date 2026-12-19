"""Run E232. Can adjacent defects bind and soften a local mode?"""

IDENTIFIER = "E232"
SOURCES = {
    "dm": {
        "checks": ["dm32_results.json", "bond"],
        "control": "dm32_results.json",
        "values": ["bond_probe", "curvature_ratio"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
