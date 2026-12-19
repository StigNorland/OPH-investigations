"""Run E206. What limits does the continuum stiffness approach?"""

IDENTIFIER = "E206"
SOURCES = {
    "dm": {
        "checks": [],
        "control": "control_results.json",
        "fields": ["DM06_continuum"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
