"""Run E009. Can wave propagation fix both area and kinetic response?"""

IDENTIFIER = "E009"
SOURCES = {
    "geometry": {"checks": ["E009 determinant 0.2", "E009 determinant 0.7"]},
    "cube": {"checks": ["E009 kinetic bound"], "values": ["model", "ground"]},
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
