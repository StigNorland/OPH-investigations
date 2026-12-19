"""Run E222. How do spatial stresses enter the source?"""

IDENTIFIER = "E222"
SOURCES = {"scaling": {"checks": ["E222 prescribed stress vertex"]}}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
