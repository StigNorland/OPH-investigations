"""Run E019. Can the moving pair detect a separate source?"""

IDENTIFIER = "E019"
SOURCES = {
    "conventions": {
        "checks": ["E019 full sector reflection"],
        "values": ["reflection"],
    },
    "fermions": {
        "checks": ["E019 exact sixth moment", "E019 torus", "E019 hopping sensitivity"],
        "values": ["sixth_u_squared_coefficient", "positive_hop", "negative_hop"],
    },
    "audit": {"checks": ["sixth"], "values": ["observed/sixth_moment"]},
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
