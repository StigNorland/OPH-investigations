"""Run E079. Can a stationary excitation slow an exterior clock?"""

IDENTIFIER = "E079"
SOURCES = {
    "clock": {"checks": ["internal", "saved results"], "values": ["scope", "observed"]}
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
