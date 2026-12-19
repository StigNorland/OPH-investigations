"""Run E049. Can arrival times distinguish distance shells?"""

IDENTIFIER = "E049"
SOURCES = {
    "native": {
        "checks": [
            "E049 all pairs shell 1",
            "E049 all pairs shell 2",
            "E049 all pairs shell 3",
            "E049 ranks",
        ],
        "values": ["first_arrival"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
