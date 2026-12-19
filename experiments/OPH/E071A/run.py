"""Run E071A. Does switching change the effective speed?"""

IDENTIFIER = "E071A"
SOURCES = {
    "telegraph": {
        "checks": ["E071A static harmonic speed", "E071A fast switch limit"],
        "values": ["crossings"],
    },
    "waves": {
        "checks": ["E071A speed limits"],
        "values": ["telegraph_rate_s_v_t_sd_coherence"],
    },
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
