"""Run E435. Can several observers read the same event?"""

IDENTIFIER = "E435"
SOURCES = {"history": {"checks": ["SSV_Experiment_35_results.json"]}}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
