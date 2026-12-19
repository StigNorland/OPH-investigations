"""Run E217. How quickly can the proposed response develop?"""

IDENTIFIER = "E217"
SOURCES = {
    "dm": {"checks": [], "control": "control_results.json", "fields": ["DM17_response"]}
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from experiments.runner import run_experiment

    run_experiment(__file__, IDENTIFIER, SOURCES)
