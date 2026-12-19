"""Run E013. What changes when a fermion is added at one site?"""

IDENTIFIER = "E013"
SOURCES = {
    "cube": {"checks": ["E013 source", "E013 neighbors"], "values": ["model", "source"]}
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
