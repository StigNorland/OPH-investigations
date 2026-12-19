"""Run E011. Can the free cone determine the interacting pole?"""

IDENTIFIER = "E011"
SOURCES = {
    "geometry": {
        "checks": ["E011 variance on assumed density interval", "E011 free cone"]
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
