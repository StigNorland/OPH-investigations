"""Run E112. Can the moving-pair calculation reproduce the frozen control?"""

IDENTIFIER = "E112"
SOURCES = {
    "equilibrium": {
        "checks": [
            "E112 two Newton starts",
            "E112 field and orbital equations",
            "E112 equilibrium grid refinement",
            "E112 prepared energy stationary",
            "E112 curvature limit",
            "E112 unitary spectral evolution",
            "E112 independent starting profiles",
            "E112 second order integrator",
        ],
        "values": [
            "historical",
            "profiles",
            "residual_histories",
            "refined",
            "moving",
            "extrapolations",
            "extrapolated_mass",
            "frozen",
        ],
    },
    "bridge12": {
        "checks": [
            "hubbard_frozen.csv",
            "hubbard_half_kick.csv",
            "hubbard_mobile.csv",
            "hubbard_quarter_kick.csv",
            "hubbard_refined.csv",
            "hubbard_results.json",
            "hubbard_screen_mass_125.csv",
            "hubbard_screen_mass_500.csv",
            "hubbard_unforced.csv",
            "results.json",
            "trace_frozen.csv",
            "trace_half_dt.csv",
            "trace_half_kick.csv",
            "trace_mobile.csv",
            "trace_unforced.csv",
        ],
        "values": [
            "scope",
            "frozen_pair_end_baseline_and_fresh",
            "mass_baseline_and_fresh",
            "frozen_pair_max_error",
            "programs",
        ],
    },
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
