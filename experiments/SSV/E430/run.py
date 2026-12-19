"""Run E430. Can a reversible interaction leave a record?"""

IDENTIFIER = "E430"
SOURCES = {"history": {"checks": ["SSV_Experiment_30_trace.csv"]}}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
