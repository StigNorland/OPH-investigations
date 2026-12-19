"""Run E029. What does angular averaging do to the exchange kernel?"""

IDENTIFIER = "E029"
SOURCES = {
    "continuum": {
        "checks": ["E029 angular integral"],
        "values": ["log_radial_multipliers"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
