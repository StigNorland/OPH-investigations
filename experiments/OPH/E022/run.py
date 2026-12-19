"""Run E022. Can exchange be bounded after antisymmetrization?"""

IDENTIFIER = "E022"
SOURCES = {
    "fermions": {
        "checks": ["E022 Gram", "E022 conditional cutoff"],
        "values": ["conditional_lower"],
    },
    "audit": {"checks": ["exchange"], "values": ["observed/exchange_norms"]},
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
