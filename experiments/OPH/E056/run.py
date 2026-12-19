"""Run E056. Does conserved agreement guarantee linear waves?"""

IDENTIFIER = "E056"
SOURCES = {"waves": {"checks": ["E056 quadratic branch"]}}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
