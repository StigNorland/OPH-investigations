"""Run E055. Can a finite repair time account for resistance?"""

IDENTIFIER = "E055"
SOURCES = {
    "waves": {
        "checks": ["E055 damping regimes", "E055 twist"],
        "values": ["relaxation_roots"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
