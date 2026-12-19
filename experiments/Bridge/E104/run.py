"""Run E104. Do two clocks respond equally to bending?"""

IDENTIFIER = "E104"
SOURCES = {"bridge": {"checks": ["E104 nonuniversal"], "values": ["clock_B_ratios"]}}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
