"""Run E061. Does a conserved lattice energy guarantee conserved momentum?"""

IDENTIFIER = "E061"
SOURCES = {
    "waves": {"checks": ["E061 spatial discretization"], "values": ["momentum_drift"]}
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
