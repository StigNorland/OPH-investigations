"""Run E211. When does the symmetric state lose stability?"""

IDENTIFIER = "E211"
SOURCES = {
    "scaling": {
        "checks": ["E211 loss of stability"],
        "values": ["capacity_drive_minimum_quadratic"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
