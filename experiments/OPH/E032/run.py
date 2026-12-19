"""Run E032. Does the physical packet survive the change of basis?"""

IDENTIFIER = "E032"
SOURCES = {
    "continuum": {
        "checks": ["E032 counts", "E032 packet table"],
        "values": ["interacting_rows", "cross_and_free"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
