"""Run E024. Can detuning separate the other channels?"""

IDENTIFIER = "E024"
SOURCES = {
    "continuum": {
        "checks": ["E024 seven detuned channels"],
        "values": ["threshold_detuning"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
