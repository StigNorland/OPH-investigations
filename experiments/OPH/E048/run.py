"""Run E048. Does a finite chart change preserve the interval?"""

IDENTIFIER = "E048"
SOURCES = {"waves": {"checks": ["E048 chart"], "values": ["intervals"]}}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
