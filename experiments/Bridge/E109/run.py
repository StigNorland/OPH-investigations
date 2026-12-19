"""Run E109. Does a bound pair retain a coherent response with increasing length?"""

IDENTIFIER = "E109"
SOURCES = {
    "bridge": {
        "checks": ["E109 finite lengths", "E109 dispersion and residue"],
        "values": ["finite_energy_residue", "pair_energy_residue"],
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
