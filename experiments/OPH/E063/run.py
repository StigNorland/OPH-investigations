"""Run E063. Is a shared mediator enough to equalize speeds?"""

IDENTIFIER = "E063"
SOURCES = {"waves": {"checks": ["E063 unequal speeds"]}}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
