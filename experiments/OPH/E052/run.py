"""Run E052. How can we detect information leaving the probe?"""

IDENTIFIER = "E052"
SOURCES = {
    "native": {
        "checks": ["E052 volume g=32", "E052 volume g=33"],
        "values": ["contact_columns", "contact_32", "contact_33"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
