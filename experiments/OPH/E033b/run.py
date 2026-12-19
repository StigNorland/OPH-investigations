"""Run E033b. How much information can a binary link read out?"""

IDENTIFIER = "E033b"
SOURCES = {
    "response": {
        "checks": ["E033b link readout arithmetic"],
        "values": ["information_bits"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
