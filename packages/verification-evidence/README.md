# Reproduction evidence

The input snapshot is dated 19 November 2026. The audit is dated 20 November 2026. The seven Markdown documents and their duplicate with a PDF extension are preserved in `inputs/`. File hashes and the repository revision appear in `provenance.json`. The numerical comparisons here are retrospective checks against published results. They carry no new preregistration or repository review verdict.

## Independent calculations

Use Python with the versions of NumPy and SciPy recorded in the provenance file. From the unpacked bundle directory, run the following commands. Fresh output filenames preserve the archived receipts.

```sh
export OPENBLAS_NUM_THREADS=1
python independent/verify_dm32.py > independent/dm32_fresh.json
python independent/verify_controls.py > independent/controls_fresh.json
python independent/verify_dm29.py > independent/dm29_fresh.txt
python check_results.py
```

The comparison program reads the archived filenames. To test a new run against the same thresholds, work on a second copy of this bundle and place the new JSON at `independent/dm32_results.json` and `independent/control_results.json` before running it. Floating-point differences between BLAS implementations are expected, particularly among the three almost-degenerate 10⁻¹² curvatures.

DM-32 uses a periodic ring inherited from SCREEN-16/17. Defect positions are zero-based. Every other cell starts fully aligned. The numerical solution stays on the seeded symmetric branch, then the independent Hessian admits all 15 tangent directions per cell. The six ring sizes are sensitivity checks. Matching the printed values identifies a compatible reconstruction of the historical run. The original DM-32 executable and its array ordering were absent from the supplied files.

DM-29 uses a different trial family from the source. The probe is the even sum of two radially displaced Gaussians with an axial Gaussian envelope. Both integrations use model coordinates scaled by the binary half-separation. Values are quotients for the chosen trial functions.

## Repository equation rerun

From the SMF repository at the revision in the provenance file, run the committed instrument with an existing empty output directory. This instrument imports SymPy as well as NumPy and SciPy.

```sh
mkdir -p /tmp/smf-audit-158
OPENBLAS_NUM_THREADS=1 python3 instruments/physical-screen-full-replay/independent.py /tmp/smf-audit-158
```

Its stage results and mutation controls are in `smf-158/`. The capture-integrity log is from the three committed read-only capture verifiers. The expected narrow-pulse discrepancy is retained in the archived output.

## October source-code reruns

`screen32/replay.py` is the gravity branch’s final source-derived reconstruction. The two output filenames were redirected from the original /mnt/data location to the run directory. All three supplied mesh sizes ran, including time evolution.

```sh
cd screen32
for n in 5 7 9; do OPENBLAS_NUM_THREADS=1 SSV_N="$n" python3 replay.py; done
```

`history/` contains source-derived scripts, their logs and the files generated during this audit. The selected H30 code is the final flux-coupled variant. The H34 and H35 corrections, the final H35 trial count, and the H39 recorded amendment were applied before replay. H38 concatenates the two archived Python calculation cells. H34's outputs are inputs to H35. From a writable copy of the history directory, run:

```sh
for n in 34 34_checks 34_shape 35 36 37 38 39 30; do OPENBLAS_NUM_THREADS=1 python3 "SSV_Experiment_$n.py"; done
```

The included `recover.py` records which captured script definitions and amendments produced those files. Its repository path names the local checkout used in this audit. The resulting CSVs and JSON files are fresh run products. The supplied archive did not provide the original CSV files or their hashes to compare against them.
