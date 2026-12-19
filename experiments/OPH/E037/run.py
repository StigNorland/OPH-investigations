"""Run E037. What happens when clocks and light use a shared metric?"""

IDENTIFIER = "E037"
SOURCES = {"response": {"checks": ["E037 assumed metric"]}}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
