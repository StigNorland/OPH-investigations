"""Run E067. Can averaging orientations suppress anisotropy?"""

IDENTIFIER = "E067"
SOURCES = {"waves": {"checks": ["E067 angular moments"], "values": ["averaged"]}}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
