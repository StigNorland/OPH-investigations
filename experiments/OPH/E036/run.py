"""Run E036. Can light and screen exchange energy consistently?"""

IDENTIFIER = "E036"
SOURCES = {
    "response": {
        "checks": ["E036 reciprocal coupling"],
        "values": ["screen_light_energy_error"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
