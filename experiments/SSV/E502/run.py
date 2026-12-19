"""Run E502. Does the field remember which way the source turned?"""

IDENTIFIER = "E502"
SOURCES = {
    "direction": {
        "checks": [
            "balanced_north.csv",
            "balanced_south.csv",
            "coast.csv",
            "erased.csv",
            "free_balanced_north.csv",
            "free_balanced_south.csv",
            "free_north.csv",
            "free_south.csv",
            "north.csv",
            "results.json",
            "smooth_north.csv",
            "smooth_south.csv",
            "south.csv",
            "stop.csv",
        ],
        "values": ["scope", "programs"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
