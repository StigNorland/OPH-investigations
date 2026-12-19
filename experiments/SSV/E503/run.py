"""Run E503. Can equal energy produce different apparent inertia?"""

IDENTIFIER = "E503"
SOURCES = {
    "field": {
        "checks": [
            "deform_n288_dt16_L0.csv",
            "deform_n288_dt16_L4.csv",
            "fast_n288_dt16_L0.csv",
            "fast_n288_dt16_L4.csv",
            "fast_n384_dt20_L0.csv",
            "fast_n384_dt20_L4.csv",
            "free_n288_dt16_L0.csv",
            "half_n288_dt16_L0.csv",
            "half_n288_dt16_L4.csv",
            "reference.csv",
            "rest_n288_dt16_L0.csv",
            "rest_n288_dt16_L4.csv",
            "results.csv",
            "slow_n288_dt16_L0.csv",
            "slow_n288_dt16_L4.csv",
            "slow_n384_dt20_L0.csv",
            "slow_n384_dt20_L4.csv",
            "steer_n192_dt10_L0.csv",
            "steer_n192_dt10_L4.csv",
            "steer_n288_dt16_L0.csv",
            "steer_n288_dt16_L1.csv",
            "steer_n288_dt16_L2.csv",
            "steer_n288_dt16_L4.csv",
            "steer_n288_dt16_L8.csv",
            "steer_n288_dt24_L0.csv",
            "steer_n288_dt24_L4.csv",
            "steer_n384_dt20_L0.csv",
            "steer_n384_dt20_L4.csv",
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
