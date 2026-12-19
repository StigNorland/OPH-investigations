"""Run E035. Does one clock law imply one light travel time?"""

IDENTIFIER = "E035"
SOURCES = {
    "response": {
        "checks": ["E035 choice of coupling"],
        "values": ["arrival_difference"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
