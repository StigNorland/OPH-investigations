"""Run E017. Does a localized excitation affect packet spreading?"""

IDENTIFIER = "E017"
SOURCES = {
    "cube": {
        "checks": [
            "E017 up intensity 2",
            "E017 up inferred scale 2",
            "E017 up inferred timing 2",
            "E017 up intensity 4",
            "E017 up inferred scale 4",
            "E017 up inferred timing 4",
            "E017 blind launch",
            "E017 down intensity 2",
            "E017 down inferred scale 2",
            "E017 down inferred timing 2",
            "E017 down intensity 4",
            "E017 down inferred scale 4",
            "E017 down inferred timing 4",
        ],
        "values": ["up", "blind_error", "down"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
