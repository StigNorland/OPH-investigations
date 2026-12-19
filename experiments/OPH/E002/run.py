"""Run E002. How often does uniform resampling move the source?"""

IDENTIFIER = "E002"
SOURCES = {
    "geometry": {"checks": ["E002 uniform resampling"], "values": ["move_probability"]}
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
