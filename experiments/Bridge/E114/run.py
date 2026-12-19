"""Run E114. How long does the response to a turn persist?"""

IDENTIFIER = "E114"
SOURCES = {
    "bridge14": {
        "checks": [
            "bisect_10_parallel_T5_L8.csv",
            "bisect_30_parallel_T5_L8.csv",
            "bisect_60_parallel_T5_L8.csv",
            "chord.json",
            "chord_10_parallel_T5_L8.csv",
            "chord_30_parallel_T5_L8.csv",
            "chord_60_parallel_T5_L8.csv",
            "controls.json",
            "fixed_10_parallel_T5_L8.csv",
            "fixed_30_parallel_T5_L8.csv",
            "fixed_60_parallel_T5_L8.csv",
            "geometry.json",
            "locked_10_parallel_T5_L8.csv",
            "locked_30_parallel_T5_L8.csv",
            "locked_60_parallel_T5_L8.csv",
            "long_10_distributed_T5_L8.csv",
            "long_30_distributed_T5_L8.csv",
            "long_30_end_T5_L8.csv",
            "long_60_distributed_T5_L8.csv",
            "longcheck_60_distributed_T5_L8.csv",
            "main_0_distributed_T5_L8.csv",
            "main_10_distributed_T5_L8.csv",
            "main_10_end_T5_L8.csv",
            "main_30_distributed_T5_L8.csv",
            "main_30_end_T5_L8.csv",
            "main_60_distributed_T5_L8.csv",
            "main_60_end_T5_L8.csv",
            "rate_10_distributed_T2.5_L8.csv",
            "rate_10_end_T2.5_L8.csv",
            "rate_30_distributed_T7.5_L8.csv",
            "rate_30_end_T7.5_L8.csv",
            "rate_60_distributed_T15_L8.csv",
            "rate_60_end_T15_L8.csv",
            "refine_10_distributed_T5_L8.csv",
            "refine_60_distributed_T5_L8.csv",
            "refine_60_end_T5_L8.csv",
            "results.json",
            "span_30_distributed_T5_L12.csv",
            "span_30_distributed_T5_L4.csv",
            "span_30_end_T5_L12.csv",
            "span_30_end_T5_L4.csv",
        ],
        "values": ["scope", "schema_note", "programs"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
