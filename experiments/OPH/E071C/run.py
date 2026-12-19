"""Run E071C. Can a fluctuating medium destabilize waves?"""

IDENTIFIER = "E071C"
SOURCES = {
    "telegraph": {
        "checks": ["E071C unstable band", "E071C stable reference points"],
        "values": ["resonance"],
    },
    "waves": {"checks": ["E071C exact monodromy"], "values": ["floquet"]},
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
