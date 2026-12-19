"""Run E059. Can local updates preserve constraints with finite propagation?"""

IDENTIFIER = "E059"
SOURCES = {
    "waves": {
        "checks": ["E059 constraint waves", "E059 delayed instability"],
        "values": ["delayed_growth"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
