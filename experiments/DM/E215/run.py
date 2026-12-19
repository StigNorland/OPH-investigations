"""Run E215. What fixes the low-frequency pole coefficient?"""

IDENTIFIER = "E215"
SOURCES = {
    "dm": {
        "checks": [],
        "control": "control_results.json",
        "fields": ["DM15_16_IR_coefficient"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
