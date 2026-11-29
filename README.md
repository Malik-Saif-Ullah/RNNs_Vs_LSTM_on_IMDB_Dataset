# Simple RNN vs LSTM on IMDB

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Malik-Saif-Ullah/RNNs_Vs_LSTM_on_IMDB_Dataset/blob/main/notebooks/RNN_vs_LSTM_on_IMDB_Dataset.ipynb)

Work for **CSE848 Class Activity and Assignment 2**. A SimpleRNN and an LSTM are trained on the Keras IMDB movie review dataset (binary sentiment) under identical conditions, compared on accuracy, F1, training time and size, then probed with two controlled experiments and one improvement attempt.

Click the badge to open the notebook in Google Colab, then choose **Runtime > Run all**. A GPU is optional.

## Contents

* [Repository layout](#repository-layout)
* [Quick start](#quick-start)
* [Experimental setup](#experimental-setup)
* [Results](#results)
* [Analysis](#analysis)
* [Method notes](#method-notes)
* [Handout checklist](#handout-checklist)

## Repository layout

```
notebooks/
    RNN_vs_LSTM_on_IMDB_Dataset.ipynb    the full project, runs top to bottom
results/                           tables and figures written by the notebook
scripts/
    set_github_username.py         fills in the Colab link
    update_readme.py               copies results and analysis into this README
requirements.txt
README.md
```

## Quick start

**Colab (recommended).** Use the badge above. The notebook downloads the dataset through `keras.datasets.imdb`, so the runtime needs internet access.

**Local.**

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter lab notebooks/RNN_vs_LSTM_on_IMDB_Dataset.ipynb
```

The notebook writes its tables and figures to `results/`. Seeds are fixed, but GPU kernels can still cause small run to run differences, and timings depend on the hardware.

## Experimental setup

| Item | Setting |
|:--|:--|
| Data | Keras IMDB, 5,000 word vocabulary, ids pre encoded |
| Subsets (seed 42) | 6,000 train, 1,500 validation, 2,000 test reviews |
| Sequence length | 120 tokens (240 in Experiment 1) |
| Architecture | Embedding(32), then SimpleRNN(32) or LSTM(32), then Dense(1, sigmoid) |
| Training | Adam, binary cross entropy, 3 epochs, batch size 128 |
| Metrics | Test accuracy, test F1, training time in seconds, parameter count |

Required runs, for both models:

| Run | Max sequence length | Hidden units |
|:--|--:|--:|
| Baseline | 120 | 32 |
| Experiment 1 | 240 | 32 |
| Experiment 2 | 120 | 64 |

Improvement challenge: one model and one extra change, chosen by a rule fixed in advance (see the method notes).

## Results

<!-- RESULTS:START -->
_Not generated yet. Run the notebook, copy its `results` folder into this repository, then run `python scripts/update_readme.py`._
<!-- RESULTS:END -->

## Analysis

<!-- ANALYSIS:START -->
_Not generated yet. It is written by the notebook from the observed numbers._
<!-- ANALYSIS:END -->

## Method notes

* **Splits.** Validation reviews come from the official train split and do not overlap the training reviews. Test reviews come from the official test split. The test set is evaluated once per run, after training, and never used to choose anything.
* **Fair comparison.** Every run uses the same data subsets, the same seed (42) and the same optimizer settings. Only the factor under study changes.
* **Padding.** Keras defaults: zeros are added at the front and long reviews are cut from the front, so the last tokens are kept. The Embedding layer has no padding mask, following the plain architecture in the handout.
* **Training time.** Wall clock time of `model.fit`, including the validation pass after every epoch, measured after one warm up so the first run is not penalised by start up cost. Compare ratios between models rather than raw seconds.
* **Train accuracy in the tables** is measured again on the finished model. The value Keras reports during training is a running average over the epoch and understates the final fit.
* **F1** is computed for the positive class at a 0.5 threshold.
* **Noise.** With 2,000 test reviews, accuracy has a sampling error of about 1 to 2 points at the 95% level. The analysis compares gaps against a rough noise band, and a supplementary run repeats the baselines with five more seeds.
* **Improvement rule.** The model with the higher baseline validation accuracy is chosen. If its train minus validation accuracy gap exceeds 5 points, the change is Dropout(0.3) before the output layer. Otherwise the change is 6 epochs instead of 3. Success is judged on validation accuracy first, and test accuracy is reported alongside.

## Handout checklist

| Required item | Where |
|:--|:--|
| Executable notebook | `notebooks/RNN_vs_LSTM_on_IMDB_Dataset.ipynb` |
| Table with six required runs plus the improvement attempt | Results section, `results/results_table.csv` |
| Validation accuracy versus epoch for both baselines | Figure 1 |
| Bar chart of test F1 and training time | Figure 2 |
| Analysis of 200 to 300 words | Analysis section, `results/analysis.md` |
