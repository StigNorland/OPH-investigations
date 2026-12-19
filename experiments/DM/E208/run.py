"""Run E208. Can spherical energy balance select a radius?"""

IDENTIFIER = "E208"
SOURCES = {
    "scaling": {"checks": ["E208 spherical minimum"], "values": ["domain_scales"]}
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
