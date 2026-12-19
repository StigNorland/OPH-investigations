"""Run E003. Can sector weights identify energy uniquely?"""

IDENTIFIER = "E003"
SOURCES = {
    "geometry": {
        "checks": ["E003 sector shift", "E003 illustrative coherence"],
        "values": ["coherence_control"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
