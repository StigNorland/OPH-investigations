"""Run E040. Can a stationary source sustain another field?"""

IDENTIFIER = "E040"
SOURCES = {
    "response": {
        "checks": ["E040 coupled equilibria"],
        "values": ["five_site_interior_uv"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
