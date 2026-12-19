"""Run E107. Can the same temporal bounds be used for both cubes?"""

IDENTIFIER = "E107"
SOURCES = {
    "conventions": {
        "checks": [
            "E107 ordinary cube is inequivalent",
            "E107 recomputed inequality",
            "E107 test of coefficient transfer",
        ],
        "values": ["pi_flux", "zero_flux"],
    },
    "bridge": {
        "checks": ["E107 signed cube has two eigenvalues", "E107 bound arithmetic"],
        "values": ["signed_bounds", "lower_bounds"],
    },
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
