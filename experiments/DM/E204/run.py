"""Run E204. Which radial stiffness would give flat circular speeds?"""

IDENTIFIER = "E204"
SOURCES = {"scaling": {"checks": ["E204 radial requirement"]}}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
