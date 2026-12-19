"""Run E214. Can a common frame change preserve relative gradients?"""

IDENTIFIER = "E214"
SOURCES = {"scaling": {"checks": ["E214 joint shift"]}}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
