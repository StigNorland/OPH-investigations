"""Run E047. Can a change of coordinates mimic a field?"""

IDENTIFIER = "E047"
SOURCES = {
    "waves": {
        "checks": ["E047 one-form constraints", "E047 rechart"],
        "values": ["pure_gauge_norm_squared"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
