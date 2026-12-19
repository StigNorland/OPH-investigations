"""Run E110. Do the single particle and the pair move alike?"""

IDENTIFIER = "E110"
SOURCES = {
    "bridge": {
        "checks": ["E110 maximum pair speed", "E110 mass"],
        "values": ["coupling_top_speed_mass"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
