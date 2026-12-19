"""Run E031. Do radial matrix elements agree across trial pairs?"""

IDENTIFIER = "E031"
SOURCES = {
    "continuum": {"checks": ["E031 four radial pairs"], "values": ["contact_ratios"]}
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
