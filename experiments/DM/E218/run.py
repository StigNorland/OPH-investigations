"""Run E218. Can a static profile resist collapse?"""

IDENTIFIER = "E218"
SOURCES = {"scaling": {"checks": ["E218 competing charge"]}}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
