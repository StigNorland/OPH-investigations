"""Run E043. Does reversing the drive and readout change the response?"""

IDENTIFIER = "E043"
SOURCES = {
    "conventions": {
        "checks": [
            "E043 drive_1_read_0 direct kicks",
            "E043 drive_0_read_1 direct kicks",
            "E043 direction resolved",
        ],
        "values": ["kicks"],
    },
    "response": {
        "checks": [
            "E043 transient table with reversed indices",
            "E043 stationary",
            "E043 exterior",
        ],
        "values": [
            "drive_1_read_0",
            "drive_0_read_1",
            "stationary_profile",
            "stationary_11",
        ],
    },
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
