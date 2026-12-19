"""Run E073b. Does one reported contrast identify a matching?"""

IDENTIFIER = "E073b"
SOURCES = {
    "native": {
        "checks": ["E073b alternative matching scan"],
        "values": ["example_only", "matching_scan"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
