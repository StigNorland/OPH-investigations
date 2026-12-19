"""Run E072. Does the memory model reproduce the blank-state dynamics?"""

IDENTIFIER = "E072"
SOURCES = {
    "native": {
        "checks": ["E072 exact intertwiner", "E072 echo", "E072 scaled generator"]
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
