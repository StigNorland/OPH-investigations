"""Run E045. Can tensor waves preserve the constraints?"""

IDENTIFIER = "E045"
SOURCES = {
    "waves": {
        "checks": [
            "E045 TT evolution",
            "E045 native divergence",
            "E045 generic failure and projected control",
        ],
        "values": ["tensor"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
