"""Run E041. Does an occupation potential survive release?"""

IDENTIFIER = "E041"
SOURCES = {
    "response": {
        "checks": ["E041 anchored port", "E041 mobile decay"],
        "values": ["anchored_phi"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
