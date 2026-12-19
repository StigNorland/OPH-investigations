"""Run E306. Does energy balance hold locally during the pulse?"""

IDENTIFIER = "E306"
SOURCES = {"structure": {"checks": ["E306 local continuity"]}}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
