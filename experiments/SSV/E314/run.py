"""Run E314. Can winding persist on a small ring?"""

IDENTIFIER = "E314"
SOURCES = {"structure": {"checks": ["E314 ring"]}}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
