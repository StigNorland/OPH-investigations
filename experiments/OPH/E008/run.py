"""Run E008. Does the action fix the physical clock?"""

IDENTIFIER = "E008"
SOURCES = {"geometry": {"checks": ["E008 clock normalization"]}}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
