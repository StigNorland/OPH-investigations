"""Run E027. Does exclusion eliminate the small-box obstruction?"""

IDENTIFIER = "E027"
SOURCES = {
    "continuum": {
        "checks": ["E027 witness normalization", "E027 fixed box obstruction control"],
        "values": [
            "m1_contact_weight",
            "finite_box_upper",
            "E027 pole term at eta=1e-6",
        ],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
