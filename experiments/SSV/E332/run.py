"""Run E332. Does the recovered screen calculation agree at multiple sizes?"""

IDENTIFIER = "E332"
SOURCES = {
    "screen": {
        "checks": [
            "ssv_exp32_results_N5.json",
            "ssv_exp32_results_N7.json",
            "ssv_exp32_results_N9.json",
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
