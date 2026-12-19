"""Run E038. Does the electromagnetic source include stress and flux?"""

IDENTIFIER = "E038"
SOURCES = {"response": {"checks": ["E038 radiation trace and flux"]}}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
