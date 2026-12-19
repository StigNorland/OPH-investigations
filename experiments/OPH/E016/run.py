"""Run E016. Do both spin channels see the same response?"""

IDENTIFIER = "E016"
SOURCES = {
    "cube": {
        "checks": [
            "up refinement",
            "E016 up",
            "down free",
            "E016 timing hypothesis",
            "down refinement",
            "E016 down",
        ],
        "values": ["up", "down"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
