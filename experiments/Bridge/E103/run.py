"""Run E103. Can a local oscillator serve as a clock?"""

IDENTIFIER = "E103"
SOURCES = {
    "bridge": {
        "checks": ["E103 oscillator within 0.01 percent of numerical periods"],
        "values": ["linear_periods"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
