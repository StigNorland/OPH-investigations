"""Run E066. How much isotropy do twelve ports provide?"""

IDENTIFIER = "E066"
SOURCES = {
    "waves": {"checks": ["E066 scalar vector tensor"], "values": ["single_cell"]}
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
