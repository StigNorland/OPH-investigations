"""Run E312. How much stress does a planar wall carry?"""

IDENTIFIER = "E312"
SOURCES = {"structure": {"checks": ["E312 planar stress trace"]}}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
