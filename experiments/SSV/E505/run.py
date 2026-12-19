"""Run E505. Does changing direction require a universal write cost?"""

IDENTIFIER = "E505"
SOURCES = {
    "write": {
        "checks": [
            "bench.csv",
            "bench_load_0.1.csv",
            "bench_load_0.2.csv",
            "bench_load_0.4.csv",
            "bench_reverse_0.1.csv",
            "bench_reverse_0.2.csv",
            "bench_reverse_0.4.csv",
            "clocks.csv",
            "drive.csv",
            "fine_rate_1.5_1e-04.csv",
            "fine_rate_1.5_1e-05.csv",
            "fine_rate_1.5_1e-06.csv",
            "fine_rate_3_1e-04.csv",
            "fine_rate_3_1e-05.csv",
            "fine_rate_3_1e-06.csv",
            "fine_rate_5_1e-04.csv",
            "fine_rate_5_1e-05.csv",
            "fine_rate_5_1e-06.csv",
            "fine_speed_0.0578834_0e+00.csv",
            "fine_speed_0.182117_0e+00.csv",
            "fine_turn_15_0e+00.csv",
            "fine_turn_30_0e+00.csv",
            "fine_turn_60_0e+00.csv",
            "fine_turn_90_0e+00.csv",
            "fine_twin_0_1e-04.csv",
            "fine_twin_0_1e-05.csv",
            "fine_twin_0_1e-06.csv",
            "long_rate_5_1e-05.csv",
            "port_load_0.5.csv",
            "port_load_2.csv",
            "port_load_8.csv",
            "port_reverse_0.5.csv",
            "port_reverse_2.csv",
            "port_reverse_8.csv",
            "summary.csv",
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
