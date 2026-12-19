"""Run E317. Can an impulse move the localized configuration?"""

IDENTIFIER = "E317"
SOURCES = {
    "structure": {
        "checks": ["E317 restricted energy and lower phase"],
        "values": [
            "competing_isolated_cell",
            "competing_homogeneous_minima_per_cell",
            "restricted_impulses",
        ],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
