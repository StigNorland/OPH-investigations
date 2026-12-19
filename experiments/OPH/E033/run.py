"""Run E033. Does a fixed packet remain finite at the spectral edge?"""

IDENTIFIER = "E033"
SOURCES = {
    "continuum": {
        "checks": ["E033 edge table", "E033 endpoint refinements"],
        "values": ["fixed_packet", "limit_M_b_C"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
