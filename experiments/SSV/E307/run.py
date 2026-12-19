"""Run E307. Can the interval test distinguish the flat case?"""

IDENTIFIER = "E307"
SOURCES = {"structure": {"checks": ["E307 invariant interval"]}}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
