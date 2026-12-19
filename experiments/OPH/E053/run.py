"""Run E053. Does equal energy require equal stress?"""

IDENTIFIER = "E053"
SOURCES = {"waves": {"checks": ["E053 equal energy distinct stress"]}}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
