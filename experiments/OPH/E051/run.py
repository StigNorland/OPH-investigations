"""Run E051. Can quantum contact imitate a geometric signal?"""

IDENTIFIER = "E051"
SOURCES = {
    "native": {
        "checks": ["E051 trace g=32", "E051 trace g=33"],
        "values": ["contact_columns", "contact_32", "contact_33"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
