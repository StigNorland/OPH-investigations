"""Run E438. What can a reader infer from identical record states?"""

IDENTIFIER = "E438"
SOURCES = {"history": {"checks": ["E438 log"]}}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
