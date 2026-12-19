"""Run E001. Can seam counts alone establish entropy stationarity?"""

IDENTIFIER = "E001"
SOURCES = {
    "geometry": {
        "checks": ["E001 seam counts", "E001 volume and area"],
        "values": ["cuts"],
    },
    "audit": {"checks": ["entropy"], "values": ["observed/arithmetic"]},
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
