"""Run E111. Does a common scalar potential imply equal acceleration?"""

IDENTIFIER = "E111"
SOURCES = {
    "bridge": {
        "checks": [
            "E111 scalar shift and differential acceleration",
            "E111 hopping affects clocks differently",
        ],
        "values": ["acceleration_per_gradient", "clock_scale_single_pair"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
