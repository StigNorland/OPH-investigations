"""Run E010. Does a single geometry describe the signed cube response?"""

IDENTIFIER = "E010"
SOURCES = {
    "conventions": {"checks": ["E010 signed full operator"], "values": ["pi_flux"]},
    "cube": {
        "checks": [
            "E010 signed C0",
            "E010 moment inequality",
            "E010 moments",
            "E010 resolvent",
        ],
        "values": ["model", "ground"],
    },
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
