"""Run E305. How many transverse traceless modes can propagate?"""

IDENTIFIER = "E305"
SOURCES = {"structure": {"checks": ["E305 E335 TT and lattice zero"]}}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
