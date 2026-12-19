"""Run E028. What coupling reaches the contact threshold?"""

IDENTIFIER = "E028"
SOURCES = {
    "continuum": {
        "checks": ["E028 W0 and critical contact"],
        "values": ["W0", "coupling"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
