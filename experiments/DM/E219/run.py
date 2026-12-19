"""Run E219. Do opposite charges leave a bound remnant in one dimension?"""

IDENTIFIER = "E219"
SOURCES = {
    "collisions": {
        "checks": ["E219 charge and energy dx=0.2", "E219 charge and energy dx=0.1"],
        "values": ["1d_0.2", "1d_0.1"],
    },
    "remnants": {
        "checks": [
            "independent propagation to t=25",
            "charge balance",
            "energy drift",
            "finite windows",
            "reflection and charge conjugation",
        ],
        "values": [
            "scope",
            "compiler",
            "compiler_flags",
            "cpp_sha256",
            "alternative_velocity",
            "levels",
            "half_step",
        ],
    },
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
