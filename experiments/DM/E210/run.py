"""Run E210. Can bounded adaptation change the large-scale response?"""

IDENTIFIER = "E210"
SOURCES = {"scaling": {"checks": ["E210 bounded curvature"]}}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
