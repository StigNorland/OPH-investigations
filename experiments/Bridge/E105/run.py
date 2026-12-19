"""Run E105. Can an exponential lapse reproduce Schwarzschild optics?"""

IDENTIFIER = "E105"
SOURCES = {
    "bridge": {
        "checks": ["E105 weak agreement, finite difference"],
        "values": ["assumed_lapse_light_gr_lapse_light"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
