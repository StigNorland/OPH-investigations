"""Run E203. Can the nonlinear response change sign with source geometry?"""

IDENTIFIER = "E203"
SOURCES = {
    "scaling": {
        "checks": ["E203 compatible geometry only"],
        "values": ["signed_example", "signed_another_geometry"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
