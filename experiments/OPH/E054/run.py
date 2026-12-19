"""Run E054. Does symmetry fix how the Hamiltonian responds to strain?"""

IDENTIFIER = "E054"
SOURCES = {
    "waves": {"checks": ["E054 deformation response"]},
    "native": {
        "checks": [
            "E054 fixed potential control 32",
            "E054 fixed potential control 33",
        ],
        "values": ["contact_columns", "contact_32", "contact_33"],
    },
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
