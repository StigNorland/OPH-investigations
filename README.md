# OPH investigations

Independent experiments on [Observer Patch Holography](https://github.com/FloatingPragma/observer-patch-holography), dark matter and the Saturated Superfluid Vacuum.

## [Browse all 159 experiments and controls](experiments/README.md)

| Series | Entries | Where to start |
|---|---:|---|
| [OPH](experiments/OPH/) | 80 | [Can a stationary source slow an exterior clock?](experiments/OPH/E079/) |
| [DM](experiments/DM/) | 34 | [What happens when two defects bind?](experiments/DM/E232/) |
| [SSV](experiments/SSV/) | 30 | [Does turning require a universal write cost?](experiments/SSV/E505/) |
| [Bridge](experiments/Bridge/) | 15 | [Can a boundary produce an inverse-square response?](experiments/Bridge/E115/) |

Open a number to see the question, verdict, saved results and runnable script. The three open comparisons are in [E101](experiments/Bridge/E101/) and [E112](experiments/Bridge/E112/). A successful comparison can reproduce a negative finding.

[19 December OPH audit](docs/OPH-AUDIT.md) · [Research recap](docs/RECAP.md) · [Methods](docs/METHODS.md) · [Follow-up](docs/FOLLOWUP.md) · [Run record](results/README.md) · [Original sources](archive/README.md)

## Run the instruments

The [instrument guide](instruments/README.md) explains what each calculation measures, which assumptions we made and how to interpret the results.

From the repository root, set up Python and try the source movement test.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python experiments/OPH/E002/run.py
```

Each experiment prints the location of its fresh results under `.scratch/`. The [run guide](docs/RUNNING.md) covers requirements, batch commands and archive verification.

## Verification

The reorganization rerun reproduced all 159 saved entries within tolerance. Across 32 suites, 435 of 438 checks passed. The [three known discrepancies](results/README.md#open-comparisons) remain open.

## Contents

- [archive](archive)
- [docs](docs)
- [experiments](experiments)
- [instruments](instruments)
- [results](results)
- [tests](tests)
- [.gitattributes](.gitattributes)
- [.gitignore](.gitignore)
- [requirements.txt](requirements.txt)
- [run.py](run.py)
- [SHA256SUMS](SHA256SUMS)
- [verify.py](verify.py)
