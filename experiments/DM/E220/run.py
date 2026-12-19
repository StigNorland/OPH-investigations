"""Run E220. Does charge concentration imply binding in three dimensions?"""

IDENTIFIER = "E220"
SOURCES = {
    "collisions": {
        "checks": [
            "E220 neutral and absorbing dx=1.5",
            "E220 neutral and absorbing dx=1.2",
        ],
        "values": ["3d_1.5", "3d_1.2"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
