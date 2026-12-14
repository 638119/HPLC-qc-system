# HPLC QC System

**Browser-based quality control for HPLC chromatography runs. No install, no server, no upload.**

**Live: [shreejan-v.github.io/HPLC-qc-system](https://shreejan-v.github.io/HPLC-qc-system/)**

Drop in a sequence of HPLC runs as CSV or Excel and the page scores every run
against the rest of the batch, says which ones look wrong, explains why in
chromatographic terms, and checks whether the batch as a whole has drifted
from the runs that came before it.

Everything runs in the browser. The file never leaves the machine, which is
the practical reason a QC tool like this can be used on instrument data at
all without a data-handling conversation first.

---

## Why a single HTML file

A QC check is worth running only if it is faster than looking at the
chromatogram yourself. Anything that needs a Python environment, a server or
an upload is slower than looking, so it does not get used.

This is one `index.html`. Open it, drag a file in, read the answer. It works
from a USB stick on an instrument PC with no network, which is where
chromatography data usually lives.

---

## What it does

```
  Excel or CSV of runs
         |
         v
  Feature extraction        mean, spread, absolute and first-difference
         |                  variation, variance ratio between run halves,
         |                  direction changes
         v
  Global normalisation      scaler fitted across the whole batch, not per run
         |
         v
  Z-score detection         how far each run sits from the batch centre
         |
         v
  Rule-based diagnosis      translates a flag into a chromatographic cause
         |
         v
  Drift monitoring          PSI and Kolmogorov-Smirnov against the reference
         |
         v
  Charts, heatmap, CSV and report export
```

### Normalising across the batch, not per run

The scaler is fitted once over every run in the file. Normalising each run
against itself would hide exactly what QC is looking for: a run whose
baseline has shifted looks perfectly normal relative to its own baseline. It
is only abnormal relative to the other runs, so the comparison has to be made
across the batch.

### Drift monitoring

Two statistics, both implemented directly in the page:

- **PSI (Population Stability Index)**, binned with epsilon smoothing so an
  empty bin does not divide by zero. The usual reading: below 0.1 is stable,
  0.1 to 0.25 is worth watching, above 0.25 is a real shift.
- **Kolmogorov-Smirnov**, the largest gap between two empirical cumulative
  distributions. It makes no assumption about the shape of the distribution,
  which matters because chromatographic features are rarely normal.

A batch can pass every per-run check and still have drifted as a whole. That
is the failure mode a per-run threshold cannot see, and it is the reason
these are here.

---

## Using it

1. Open the [live page](https://shreejan-v.github.io/HPLC-qc-system/).
2. Drag in a `.xlsx`, `.xls` or `.csv` file of runs. The format is the one in
   `HPLC final/HPLC_Mock_Data_Sample.xlsx`, included here to try it with.
3. Read the flagged runs, the per-feature heatmap and the drift panel.
4. Export the scored table as CSV, or the whole assessment as a report.

---

## Repository contents

| Path | What it is |
|---|---|
| `index.html` | **The application.** One self-contained file, deployed at the link above. |
| `HPLC final/HPLC_Mock_Data_Sample.xlsx` | Sample input in the expected format. |
| `HPLC final/*.ipynb` | Exploratory notebooks from before the browser app: feature engineering, a Random Forest and an Isolation Forest on synthetic traces, and a CNN peak-detection experiment. |
| `HPLC final/HPLC (Unzipped Files)/*.py` | Standalone scripts from the same exploration, reproducing figures from two published papers on synthetic data. |
| `HPLC.zip` | Archive of the above. |

The notebooks and scripts are kept because they are where the feature set came
from, not because they are part of the application. They are exploratory work
on synthetic data and are described honestly under
[Limitations](#limitations).

---

## Implementation

Plain HTML, CSS and JavaScript. No framework, no build step, no bundler.

- **HTML5** — `<canvas>` rendering, the File API (`FileReader`) for local file
  reading, semantic layout.
- **CSS3** — custom properties for the whole colour system, CSS Grid and
  Flexbox for layout, media queries for narrow screens. No CSS framework.
- **JavaScript** — about 23 KB of vanilla ES6 in roughly 27 functions:
  parsing, feature extraction, scaling, scoring, the PSI and KS
  implementations, six chart renderers, and CSV and report export.
- **Two CDN libraries** — Chart.js 4.4.1 for the plots, SheetJS 0.18.5 to read
  `.xlsx`. Everything else is written here.

The page holds no state between sessions and sends nothing anywhere.

---

## Limitations

Stated plainly, because they decide whether this tool is useful to you.

1. **No validated detection performance.** This repository contains no
   labelled HPLC dataset and no evaluation against one, so there is no
   precision, recall or F1 figure to quote for the detector as deployed.
   Earlier versions of this README carried such figures; they were not
   reproducible from anything here and have been removed rather than left
   standing. Treat the tool as a screening aid that tells you where to look,
   not as a validated classifier.
2. **The notebooks use synthetic data.** The traces in `HPLC final/` are
   generated from sine baselines with injected artefacts, not instrument
   output. A model scoring perfectly on them has learned that the generator
   is separable, which is not a result.
3. **The CNN peak-detection experiment did not work.** Its stored output in
   `HPLC_ML_Colab.ipynb` is precision 0, recall 0, F1 0, with 359 missed
   peaks and no detections at all. It is kept as a record of what was tried.
4. **Z-score detection assumes most runs are good.** The batch supplies its
   own reference, so if half the sequence is bad, "abnormal relative to the
   batch" stops meaning "abnormal".
5. **Small batches give weak statistics.** PSI and KS on a handful of runs
   are noise. A few dozen runs is a sensible floor.
6. **Features are signal-level, not peak-level.** The tool characterises the
   shape of the trace. It does not integrate peaks, so it reports nothing
   about retention time, area, resolution or tailing as a chromatography data
   system would.
7. **Not validated for regulated use.** This is a student project. It is not
   21 CFR Part 11 compliant, has no audit trail and must not be used as a
   release-testing control.

---

## Possible next steps

- A labelled dataset and a proper evaluation, which is what would turn point 1
  above into a number
- Peak integration, so diagnoses can reference retention time and tailing
  directly
- A reference batch saved in the browser, so drift is measured against a
  chosen baseline rather than the previous file
- Per-feature contribution shown on each flagged run

---

## License

MIT.

Author: **Shreejan V** — B.Tech Biotechnology (Computational Biology),
SRM Institute of Science and Technology.
