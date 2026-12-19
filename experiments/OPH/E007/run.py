"""Run E007. Does the Gram construction select a common gravitational coupling?"""

IDENTIFIER = "E007"
SOURCES = {
    "geometry": {
        "checks": ["E007 hull", "E007 variable G"],
        "values": ["area_volume", "second_derivatives", "q_entropy_slope_area_slope_G"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
