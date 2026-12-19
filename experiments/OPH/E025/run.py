"""Run E025. How large is the contact response below threshold?"""

IDENTIFIER = "E025"
SOURCES = {
    "continuum": {
        "checks": ["E025 Gaussian ratios at cutoff 128"],
        "values": ["contact_ratios"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
