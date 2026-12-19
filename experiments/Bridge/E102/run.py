"""Run E102. How does background strain change inertia?"""

IDENTIFIER = "E102"
SOURCES = {
    "bridge": {
        "checks": [
            "E102 strain speed -0.45",
            "E102 nonlinear inertia -0.45",
            "E102 strain speed 0",
            "E102 nonlinear inertia 0",
        ],
        "values": [
            "strain_speed_relative_mass_alpha_-0.45",
            "strain_speed_relative_mass_alpha_0",
        ],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
