"""Run E223. Can positive linear exchange produce the required enhancement?"""

IDENTIFIER = "E223"
SOURCES = {"scaling": {"checks": ["E223 positive exchange"]}}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
