"""Run E004. Does protected memory fix the clock rate?"""

IDENTIFIER = "E004"
SOURCES = {"geometry": {"checks": ["E004 clocks"]}}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
