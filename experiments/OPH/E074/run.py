"""Run E074. What can strict local repair actually change?"""

IDENTIFIER = "E074"
SOURCES = {
    "native": {
        "checks": [
            "E074 conserved load",
            "E074 conserved squares",
            "E074 conserved doubles",
            "E074 conserved class",
            "E074 strict repair",
            "E074 adjacency contrast",
        ]
    }
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
