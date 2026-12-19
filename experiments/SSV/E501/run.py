"""Run E501. How large is the field correction in circular motion?"""

IDENTIFIER = "E501"
SOURCES = {
    "circular": {"checks": ["circular-results.csv"], "values": ["scope", "programs"]}
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
