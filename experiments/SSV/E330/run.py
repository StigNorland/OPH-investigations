"""Run E330. What equilibrium energy does the Gaussian source produce?"""

IDENTIFIER = "E330"
SOURCES = {
    "structure": {"checks": ["E330 Gaussian equilibrium"], "values": ["elastic_energy"]}
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
