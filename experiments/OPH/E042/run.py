"""Run E042. Can a spin excitation stay local?"""

IDENTIFIER = "E042"
SOURCES = {
    "conventions": {"checks": ["E042 alternate spin preparation"], "values": ["kicks"]},
    "response": {
        "checks": ["E042 protected source", "E042 actual contrast vs bounds"],
        "values": ["ground_delta_local", "one_spin_distances"],
    },
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
