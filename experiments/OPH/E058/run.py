"""Run E058. Can entropy stationarity remove the extra scalar?"""

IDENTIFIER = "E058"
SOURCES = {"waves": {"checks": ["E058 conditional vacuum"]}}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
