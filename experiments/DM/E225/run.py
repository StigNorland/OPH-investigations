"""Run E225. Can smoothing preserve the desired response?"""

IDENTIFIER = "E225"
SOURCES = {
    "scaling": {
        "checks": ["E225 screened response", "E225 Schur control"],
        "values": ["yukawa_first_sites"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
