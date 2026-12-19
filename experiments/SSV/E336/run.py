"""Run E336. Does a double curl give the intended tensor dispersion?"""

IDENTIFIER = "E336"
SOURCES = {"structure": {"checks": ["E336 double curl"]}}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
