"""Run E050. Does coherent transport relax like classical averaging?"""

IDENTIFIER = "E050"
SOURCES = {
    "native": {"checks": ["E050 decay vs coherent walk"], "values": ["quadrupole"]}
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
