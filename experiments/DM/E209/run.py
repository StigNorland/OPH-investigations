"""Run E209. Does an agreement offset change the stiffness?"""

IDENTIFIER = "E209"
SOURCES = {
    "scaling": {
        "checks": ["E209 offset independence", "E209 infrared exponents"],
        "values": ["slopes_1d_2d_3d"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
