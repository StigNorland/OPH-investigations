"""Run E006. Does entropy track geometry across source choices?"""

IDENTIFIER = "E006"
SOURCES = {
    "geometry": {
        "checks": ["E006 entropy slopes"],
        "values": ["q_entropy_slope_area_slope_G"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
