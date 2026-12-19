"""Run E023. How many valley channels reach threshold?"""

IDENTIFIER = "E023"
SOURCES = {
    "continuum": {
        "checks": ["E023 threshold table"],
        "values": ["threshold_detuning", "W0"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
