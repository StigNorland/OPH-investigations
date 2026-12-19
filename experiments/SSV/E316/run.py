"""Run E316. Does the five-cell state recover the original stiffness?"""

IDENTIFIER = "E316"
SOURCES = {
    "structure": {"checks": ["E316 original stiffness"], "values": ["five_cells"]}
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
