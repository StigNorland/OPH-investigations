"""Run E227. How does contact stiffness scale with chain length?"""

IDENTIFIER = "E227"
SOURCES = {
    "dm": {"checks": [], "control": "control_results.json", "fields": ["DM27_contacts"]}
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
