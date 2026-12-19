"""Run E230. Can a static source support a stable nonlinear branch?"""

IDENTIFIER = "E230"
SOURCES = {
    "dm": {
        "checks": [],
        "control": "control_results.json",
        "fields": [
            "DM30_exterior",
            "DM30_eigenvalues",
            "DM30_critical_masses",
            "DM30_nonlinear_radial",
        ],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
