"""Run E101. How much inertia does a Gaussian deformation carry?"""

IDENTIFIER = "E101"
SOURCES = {
    "equilibrium": {
        "checks": [
            "E101 quadrature agrees with the analytic derivative",
            "E101 overlapping rounding intervals",
            "E101 literal mismatch retained",
        ],
        "values": ["E101"],
    },
    "bridge": {
        "checks": [
            "E101 static field",
            "E101 restoring coefficient at stated k",
            "E101 restoring coefficient within rounding of k",
        ],
        "values": ["gaussian_mass_energy_restoring"],
    },
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
