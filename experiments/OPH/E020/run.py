"""Run E020. Does a three-particle packet retain the reported bound-band response?"""

IDENTIFIER = "E020"
SOURCES = {
    "conventions": {
        "checks": ["E020 contact and one-body sign"],
        "values": ["reflection"],
    },
    "audit": {"checks": ["pair"], "values": ["observed/two_body_top"]},
    "packet": {
        "checks": ["all finite rows", "rank", "phase", "weight"],
        "values": ["scope", "observed"],
    },
    "mirror": {
        "checks": [
            "historical phases",
            "historical weights",
            "historical far echo",
            "projection",
        ],
        "values": ["scope", "observed"],
    },
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
