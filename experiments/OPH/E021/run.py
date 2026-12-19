"""Run E021. Can the contact sector reproduce the full resolvent?"""

IDENTIFIER = "E021"
SOURCES = {
    "fermions": {
        "checks": [
            "E021 contact sector",
            "E021 reduced inverse",
            "E021 exchange",
            "E021 reference",
        ],
        "values": ["relative_contact_error", "reference_error_bound"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
