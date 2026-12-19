"""Run E034. How does the background affect polarization transfer?"""

IDENTIFIER = "E034"
SOURCES = {
    "response": {
        "checks": ["E034 transfer"],
        "values": ["speed_probability_fidelity_adjusted_time"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
