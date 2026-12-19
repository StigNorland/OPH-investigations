"""Run E113. Can a fixed delay explain the force after steering?"""

IDENTIFIER = "E113"
SOURCES = {
    "bridge13": {
        "checks": [
            "main_prior_then_coast.csv",
            "main_prior_turn.csv",
            "main_slow16.csv",
            "main_slow32.csv",
            "main_slow64.csv",
            "main_straight.csv",
            "main_turn.csv",
            "refined_prior_then_coast.csv",
            "refined_prior_turn.csv",
            "refined_slow16.csv",
            "refined_slow32.csv",
            "refined_slow64.csv",
            "refined_straight.csv",
            "refined_turn.csv",
            "results.json",
        ],
        "values": ["scope", "programs"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
