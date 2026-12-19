"""Run E436. Can outward history coexist with two-way local propagation?"""

IDENTIFIER = "E436"
SOURCES = {"history": {"checks": ["SSV_Experiment_36_trace.csv"]}}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
