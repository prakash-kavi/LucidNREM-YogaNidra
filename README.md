# Tracking Conscious Entry into NREM Sleep (Yoga Nidra) Using a Citizen Neuroscience Framework

Code and computed results for the Methods article by Prakash Kavi and Gustavo Patow, submitted to *Frontiers in Psychology* (Research Topic *Methodological Issues in Consciousness Research, Volume IV*).

The repository has two parts:

- **Power calculation and statistics** for the Anticipated Results section. These run without participant data.
- **Pilot analysis** of the pilot recordings. To protect participant privacy, the recordings are not shared, so this part is code only.

## Power calculation and statistics

| File | Purpose |
|---|---|
| `analysis/mmn_power.py` | Power to detect the MMN with a sleep wearable |
| `analysis/hits_fisher.py` | Number of LRLR hits needed for significance (one-sided Fisher exact test) |
| `analysis/plot_fig7.py` | Figure 7 |
| `results/` | The computed tables (CSV) |
| `docs/stage_contingent_rules.md` | Pseudocode of the stage-contingent tones and cues of the proposed protocol |

To reproduce the results with Python 3.9 (on Windows, use `.venv\Scripts\` instead of `.venv/bin/`):

```
python -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python -I analysis/mmn_power.py
.venv/bin/python -I analysis/hits_fisher.py
.venv/bin/python -I analysis/plot_fig7.py
```

The calculations involve no simulation, so they reproduce the CSV files in `results/` exactly. The only values taken from the recordings are the pilot noise levels, set at the top of `mmn_power.py`.

## Pilot analysis

| File | Purpose |
|---|---|
| `tools/run_ezscore.py` | Sleep staging with ezscore-f, through NIDRA |
| `tools/run_dreamento.py` | Sleep staging and plots with Dreamento, without its graphical interface |
| `analysis/session_summary.py` | Table 2 and the list of analyzed sessions |
| `analysis/pilot_noise.py` | Pilot noise levels used in the power calculation |
| `analysis/compare_scorers.py` | Agreement between ezscore-f and DreamentoScorer |
| `tools/make_scorer_figures.py` | Figures 2, 3 and 4 |
| `analysis/stages.py` | Shared helpers for the scripts above |
| `env/` | Pinned environments for NIDRA (Python 3.11) and Dreamento (Python 3.9) |

The scripts read a private folder of pseudonymized ZMax recordings, written `<private>` below:

```
<private>/
  sessions.csv          one row per session, with the hypnograms used
  raw/sub-X/ses-YY/     EEG recordings (EDF)
  derivatives/          sleep stages and figures written by the scripts
```

Run the steps in order. `<dreamento_dir>` is a local copy of [Dreamento](https://github.com/dreamento/dreamento).

**1. Score sleep stages with ezscore-f.** The third command downloads the NIDRA models once.

```
uv venv --python 3.11 .venv-nidra
uv pip install --python .venv-nidra -r env/requirements-nidra.txt
.venv-nidra/bin/python -I -c "import logging; from NIDRA import utils; utils.download_assets('models', logging.getLogger())"
.venv-nidra/bin/python -I tools/run_ezscore.py <private>
```

**2. Score sleep stages with DreamentoScorer**, for comparison. Then record the resulting hypnograms in `sessions.csv`.

```
uv venv --python 3.9 .venv-dreamento
uv pip install --python .venv-dreamento -r env/requirements-offlinedreamento.txt
.venv-dreamento/bin/python tools/run_dreamento.py <private>/raw/sub-X/ses-YY/"EEG L.edf" --dreamento <dreamento_dir>
```

**3. Analyze.** Run `session_summary.py` first, because the other two scripts use its output.

```
.venv-dreamento/bin/python -I analysis/session_summary.py <private>
.venv-dreamento/bin/python -I analysis/pilot_noise.py <private>
.venv-dreamento/bin/python -I analysis/compare_scorers.py <private>
```

**4. Draw Figures 2–4.**

```
.venv-dreamento/bin/python -I tools/make_scorer_figures.py <private> --dreamento <dreamento_dir>
```

Dreamento opens a window even when it draws off-screen, so steps 2 and 4 need a display (on a Linux server, use `xvfb-run`).

## License

Code: Apache License 2.0 (`LICENSE`). Computed results in `results/`: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Copyright 2026 Prakash Kavi and Gustavo Patow.

## Citation

If you use this code, please cite the article (see `CITATION.cff`).
