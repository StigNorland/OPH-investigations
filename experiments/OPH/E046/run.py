"""Run E046. What selects the free Einstein kinetic combination?"""

IDENTIFIER = "E046"
SOURCES = {
    "waves": {
        "checks": ["E046 E060 restricted Einstein combination"],
        "values": ["gauge_divergence_singular_values"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
