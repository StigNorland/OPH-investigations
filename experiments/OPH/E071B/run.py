"""Run E071B. Does faster switching reduce phase scatter?"""

IDENTIFIER = "E071B"
SOURCES = {
    "telegraph": {
        "checks": [
            "E071B static block variance",
            "E071B static coherence",
            "E071B narrowing",
        ],
        "values": ["crossings"],
    },
    "waves": {
        "checks": ["E071B narrowing in alternative realization"],
        "values": ["telegraph_rate_s_v_t_sd_coherence"],
    },
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
