"""Run E504. Can field preparation steer a released particle?"""

IDENTIFIER = "E504"
SOURCES = {
    "steering": {
        "checks": [
            "bench/bench_reference.csv",
            "bench/bench_summary.csv",
            "steering/coast.csv",
            "steering/coast_dipole_T10.csv",
            "steering/coast_dipole_T20.csv",
            "steering/coast_dipole_T5.csv",
            "steering/coast_direct_T10.csv",
            "steering/coast_direct_T20.csv",
            "steering/coast_direct_T5.csv",
            "steering/coast_matched_T10.csv",
            "steering/coast_matched_T20.csv",
            "steering/coast_matched_T5.csv",
            "steering/dipole_T10.csv",
            "steering/dipole_T20.csv",
            "steering/dipole_T5.csv",
            "steering/direct_T10.csv",
            "steering/direct_T20.csv",
            "steering/direct_T5.csv",
            "steering/matched_T10.csv",
            "steering/matched_T20.csv",
            "steering/matched_T5.csv",
            "steering/summary.csv",
        ],
        "values": ["scope", "excluded_blank_template", "programs"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
