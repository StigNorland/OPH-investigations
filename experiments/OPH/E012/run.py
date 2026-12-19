"""Run E012. Does the pole argument survive a same-state comparison?"""

IDENTIFIER = "E012"
SOURCES = {
    "geometry": {
        "checks": ["E012 two-pole moments", "E012 same-state identity"],
        "values": ["same_state_moments"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
