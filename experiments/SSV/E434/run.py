"""Run E434. Can scattering export a record while remaining reversible?"""

IDENTIFIER = "E434"
SOURCES = {
    "history": {
        "checks": [
            "SSV_Experiment_34_measurements.csv",
            "SSV_Experiment_34_shape_trace.csv",
        ]
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
