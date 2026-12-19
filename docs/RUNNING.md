# Running and verifying the experiments

[Project](../README.md) · [Documentation](README.md) · [Experiments](../experiments/README.md)

## Run the instruments

The [December run](../results/README.md) completed 28 suites. Three of 405 checks need review, one in E101 and two in E112. The [methods table](METHODS.md) maps the catalogue to the commands and identifies which tests are narrower controls or new alternatives. The [original instrument audit](INSTRUMENTS.md) preserves the position before reconstruction.

Tested with Python 3.12 on Linux. From the repository root, install the [tested dependencies](../requirements.txt) in a virtual environment if needed. The field suite also requires g++ with C++17. Archive verification uses only the standard library.

```sh
python3 verify.py
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python experiments/OPH/E002/run.py
python run.py --list
python run.py geometry response waves native continuum
python -m unittest discover -s tests -v
```

Use `python run.py all` for the full run, including long simulations and a local C++ build. Each invocation verifies the archive, creates a new directory under `.scratch/` and prints its location. Use `--out .scratch/my-run` to choose a new path. Each suite writes a JSON report. The packaged replays also leave working files and logs. The runner executes trusted archived Python and C++ locally. Its fresh working directories prevent accidental overwrites but do not sandbox those programs.

Exit 0 means every requested check passed. Exit 1 signals comparisons requiring review, currently expected for `bridge` and `bridge12`. Exit 2 indicates a suite execution or command-line error. Inspect the individual checks even when the command succeeds. The included unit tests check archive and result integrity as well as fast numerical controls.

## Follow-up diagnostics

The [follow-up](FOLLOWUP.md) adds 33 independent checks in four suites. All passed, including the check that the literal E101 mismatch is retained. The three original discrepancies remain in the baseline. The follow-up distinguishes preparation and time-step sensitivity, recalculates both cube models, checks probe direction with physical kicks, computes E071 statistics and tests local charge at four spatial resolutions.

```sh
python3 -m instruments.followup --list
python3 -m instruments.followup all
```

The E219 refinement suite requires g++ with C++17. Its [plot](../results/followup/collision-readout.png) illustrates why the binding criterion is sensitive to the measurement window.

## Scope

The active catalogue includes the early OPH investigations, the second EM sequence beginning at E033b, late OPH controls, the time and inertia bridge, the dark-matter series and selected SSV controls. E075–078 and E233 remain proposals in the available records. The [separate M-series](INVENTORY.md#external-ssv-series) has existing external programs. The historical source, reconstructed measurements and later interpretations are stored separately.

## Reading and verification

The [red-team audit](../archive/gravity/OPH_Gravity_Red_Team.md) and [repairs](../archive/gravity/OPH_Repairs_12_20_22.md) qualify the early gravity log. The [research ledger](../archive/ledger/gravity-research-ledger/README.md) and [crosswalk](../archive/audit/experiment-crosswalk.md) explain the overlapping numbering. Historical plans in source files describe work at the time of writing.

The current [SHA256SUMS](../SHA256SUMS) covers 313 original files and 29 navigation pages. Eight original README files now sit beside the indexes as `ORIGINAL.md`. The [original checksums](ARCHIVE-ORIGINAL.sha256) preserve the paths and digests used by the recorded runs. From the repository root, use `sha256sum -c SHA256SUMS` for byte integrity. The original [import manifest](sources.tsv) identifies the source ZIPs, retained in Git at `4fccdbb`. The current [verify.py](../verify.py) checks the extracted layout, including unexpected files. The former ZIP checker remains in Git at `ab9000c`. File integrity and scientific replication are separate checks.

## Reviewing the historical record

Recover missing protocols, match each direct test to its upstream revision and check any later corrections. The local upstream checkout at intake was `c55a7cd06910ad65ba393adc13cf6447b73e047e`. Earlier tests may have used different revisions. When sharing material with the OPH maintainers, check chat links, provenance, redistribution terms and bundled third-party code.
