"""Run E313. Can a trial profile have a preferred size?"""

IDENTIFIER = "E313"
SOURCES = {
    "structure": {
        "checks": ["E313 trial profile"],
        "values": ["trial_soliton_A_B_radius_energy"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
