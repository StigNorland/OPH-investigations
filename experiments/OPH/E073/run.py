"""Run E073. Can the prepared clock evolve independently of load?"""

IDENTIFIER = "E073"
SOURCES = {"native": {"checks": ["E073 clock decoupling"]}}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
