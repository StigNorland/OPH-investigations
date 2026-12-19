"""Run E302. Can a pulse stay confined to a single site?"""

IDENTIFIER = "E302"
SOURCES = {
    "structure": {
        "checks": ["E302 confined pulse example"],
        "values": [
            "pulse_final_positive_sites",
            "pulse_final_center",
            "pulse_positive_count_range_last_five",
        ],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
