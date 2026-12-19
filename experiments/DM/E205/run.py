"""Run E205. Can the exterior field energy supply a growing halo?"""

IDENTIFIER = "E205"
SOURCES = {"scaling": {"checks": ["E205 finite exterior"], "values": ["shell_masses"]}}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
