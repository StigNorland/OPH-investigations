"""Run E115. Can a boundary support an inverse-square response?"""

IDENTIFIER = "E115"
SOURCES = {
    "slab": {"checks": ["eight stiffnesses"], "values": ["scope", "observed"]},
    "dm": {
        "checks": [],
        "control": "control_results.json",
        "fields": ["bridge15_slab"],
    },
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
