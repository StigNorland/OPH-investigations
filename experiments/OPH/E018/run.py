"""Run E018. Do source shifts persist in larger radial volumes?"""

IDENTIFIER = "E018"
SOURCES = {
    "fermions": {
        "checks": ["E018 radial", "E018 shifts", "E018 escape"],
        "values": ["radial_columns", "radial"],
    },
    "audit": {
        "checks": ["origin"],
        "values": ["observed/radial_1", "observed/radial_2", "observed/radial_3"],
    },
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
