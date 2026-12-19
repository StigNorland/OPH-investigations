"""Run E228. What energy remains when opposite defects are separated?"""

IDENTIFIER = "E228"
SOURCES = {
    "dm": {
        "checks": [],
        "control": "control_results.json",
        "fields": ["DM28_opposite_defects"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
