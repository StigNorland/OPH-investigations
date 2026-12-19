"""Run E337. Can three vector copies supply only two tensor modes?"""

IDENTIFIER = "E337"
SOURCES = {"structure": {"checks": ["E337 three vector copies"]}}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
