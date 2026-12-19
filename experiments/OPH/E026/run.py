"""Run E026. Do the detuned terms decouple with refinement?"""

IDENTIFIER = "E026"
SOURCES = {
    "continuum": {
        "checks": ["E026 diagonal scaling only"],
        "values": ["detuned_inverse"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
