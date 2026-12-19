"""Run E044. Can agreement support conservative waves?"""

IDENTIFIER = "E044"
SOURCES = {
    "waves": {"checks": ["E044 conservative waves"], "values": ["nonzero_face_modes"]}
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
