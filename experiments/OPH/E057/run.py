"""Run E057. Which modes survive tensor repair?"""

IDENTIFIER = "E057"
SOURCES = {"waves": {"checks": ["E057 transverse scalar"]}}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
