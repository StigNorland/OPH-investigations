"""Run E039. Can agreement sustain a quadrupole?"""

IDENTIFIER = "E039"
SOURCES = {"response": {"checks": ["E039 quadrupoles"]}}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
