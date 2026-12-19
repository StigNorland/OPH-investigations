"""Run E064. Can one update rule support several dispersions?"""

IDENTIFIER = "E064"
SOURCES = {"waves": {"checks": ["E064 local massive mode"]}}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
