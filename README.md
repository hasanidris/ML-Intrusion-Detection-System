# Machine Learning-Based Intrusion Detection System

**Evaluating Decision Tree and Random Forest classifiers on network traffic data**

A semester-long cybersecurity research project developed for CPS 3300-01 – Cyber Security II at Central State University. The project evaluates two supervised machine learning models on the NSL-KDD benchmark to distinguish normal network connections from attack traffic. It compares predictive performance, detection recall, false positives, missed attacks, training time and Random Forest feature importance.

The original Python implementation is preserved. The repository includes the original experimental figures, reproduced metrics, pinned dependencies and a supplemental reproduction script.

## Experimental Results

The table below reports the verified results on the full `KDDTest+.txt` test set (22,544 records). Attack traffic is the positive class.

| Metric | Decision Tree | Random Forest |
| --- | ---: | ---: |
| Accuracy | **78.85%** | 77.07% |
| Precision | **96.65%** | 96.62% |
| Recall (attack detection rate) | **65.11%** | 61.88% |
| F1-score | **77.81%** | 75.44% |
| Training time (reference rerun) | **0.91 s** | 2.04 s |
| False positives | 290 | **278** |
| False negatives | **4,477** | 4,892 |

In this configuration, Decision Tree achieved higher accuracy, attack recall and F1-score, detecting 415 more attack records than Random Forest. Random Forest generated 12 fewer false alerts on normal traffic. The measured training times are from a reference rerun on one CPU environment; they are not hardware-independent benchmarks.

The metrics were recalculated from the original confusion matrices and independently reproduced by running the supplied source. They agree with the original execution evidence. The academic report's summary table contained different numerical values, so this repository uses the results supported by the original figures and executable code.

See [machine-readable model comparison](results/model_comparison.csv) and [reference execution log](results/execution_log.txt).

## Confusion Matrices

### Decision Tree

![Decision Tree confusion matrix: 9421 true negatives, 290 false positives, 4477 false negatives and 8356 true positives](assets/decision_tree_matrix.png)

### Random Forest

![Random Forest confusion matrix: 9433 true negatives, 278 false positives, 4892 false negatives and 7941 true positives](assets/random_forest_matrix.png)

Each matrix uses actual labels as rows and predicted labels as columns. Class 0 corresponds to normal traffic and class 1 to attack traffic. Lower false negatives indicate fewer missed attacks in this particular benchmark.

## Random Forest Feature Importance

![Top ten feature importance scores from the original Random Forest experiment](assets/feature_importance.png)

The Random Forest uses impurity-based feature importance to summarize the relative contributions of input features to its fitted trees. Source bytes, destination bytes and same-service connection rate are among the highest-ranked features in the original experiment. Importance values describe the fitted model; they do not establish causal relationships or guarantee performance on other networks.

## Dataset

The project uses the NSL-KDD benchmark with its original, predefined train and test files.

| Dataset | Total rows | Normal | Attack |
| --- | ---: | ---: | ---: |
| KDDTrain+ | 125,973 | 67,343 | 58,630 |
| KDDTest+ | 22,544 | 9,711 | 12,833 |
| Combined | **148,517** | **77,054** | **71,463** |

Each original row contains 41 network traffic features, an attack-type/normal label and a difficulty field. The difficulty field is excluded from model input. Attack categories in the benchmark include denial of service, probing, remote-to-local and user-to-root activity, but this implementation collapses every non-normal label into one binary attack class.

The supplied records include 17 attack labels occurring in the test file but absent from the training file. The evaluated recall is aggregate binary recall over the full test set, not a distinct measure for the previously unseen attack labels.

The original NSL-KDD training and testing datasets are included in this repository. See [dataset documentation, source references and SHA-256 checksums](data/README.md).

## Methodology

1. Load the original `KDDTrain+.txt` and `KDDTest+.txt` datasets with the 43 column names.
2. Remove the difficulty field from each dataset.
3. Convert `normal` labels to 0 and other labels to 1.
4. Apply scikit-learn `LabelEncoder` to the `protocol_type`, `service` and `flag` features, using the combined data to establish consistent category mappings.
5. Restore the original predefined training and testing partitions.
6. Fit `StandardScaler` on the training features and apply the same fitted transformation to the testing features.
7. Train a Decision Tree and Random Forest using the training partition.
8. Predict binary labels for all 22,544 test records.
9. Calculate evaluation metrics, confusion matrices and Random Forest feature importance, then export three PNG figures.

This documents the actual source code: it uses label encoding (not one-hot encoding) and the provided NSL-KDD train/test split (not a new random 80/20 split). The original code imports `train_test_split` but does not use it.

### Models

| Model | Configuration |
| --- | --- |
| Decision Tree | `DecisionTreeClassifier(random_state=42)` |
| Random Forest | `RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)` |

All other estimator parameters use the scikit-learn defaults for the reproduction environment. No hyperparameter search was performed.

### Evaluation Metrics

For the positive class (attack):

| Metric | Definition |
| --- | --- |
| Accuracy | (TP + TN) / (TP + TN + FP + FN) |
| Precision | TP / (TP + FP) |
| Recall | TP / (TP + FN) |
| F1-score | 2 × Precision × Recall / (Precision + Recall) |

Here TP means correctly identified attack records, TN correctly identified normal records, FP normal records incorrectly flagged as attacks, and FN attacks incorrectly classified as normal.

## Repository Structure

```text
ML-Intrusion-Detection-System/
├── README.md
├── requirements.txt
├── .gitignore
├── src/
│   └── main.py
├── data/
│   ├── README.md
│   ├── KDDTrain+.txt
│   └── KDDTest+.txt
├── assets/
│   ├── decision_tree_matrix.png
│   ├── random_forest_matrix.png
│   └── feature_importance.png
├── results/
│   ├── model_comparison.csv
│   └── execution_log.txt
└── scripts/
    └── verify_experiment.py
```

The three figures are the original academic outputs. The comparison CSV and execution log are the reproduced results. The supplemental verifier was added during repository preparation; it does not change the original code.

## Installation and Usage

### Requirements

- Python 3.12 (tested with Python 3.12.16)
- NumPy, pandas, SciPy, scikit-learn, Matplotlib and seaborn
- The two NSL-KDD text files

GPU acceleration is not required. The exact scientific package versions used for the reference rerun are provided in `requirements.txt`.

From the repository root:

```bash
python -m venv .venv
```

Activate the virtual environment using the command for your platform:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS / Linux
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

The required `KDDTrain+.txt` and `KDDTest+.txt` dataset files are already included in the `data/` folder. The original script uses relative file paths, so execute it from that folder:

```bash
cd data
python ../src/main.py
```

Expected generated outputs in the working directory:

- `figure1_dt_matrix.png`
- `figure2_rf_matrix.png`
- `figure3_feature_importance.png`

The original script prints all metrics and training times to the terminal. Running it again overwrites the generated PNG files in the working directory, not the preserved figures in `assets/`.

## Reproduction Checks

The reference run completed successfully with Python 3.12.16 and scikit-learn 1.8.0. The supplemental script verifies the two datasets and re-executes the unchanged source in a temporary directory, then checks its predictions and generated artifacts.

Run the verifier from the repository root after installing the dependencies and adding the data:

```bash
python scripts/verify_experiment.py
```

If the files are stored elsewhere, specify their directory:

```bash
python scripts/verify_experiment.py --data-dir /path/to/dataset
```

| Verification | Result |
| --- | --- |
| Original dataset checksums | 2/2 matched |
| Dataset shapes | 125,973 × 43 and 22,544 × 43 |
| Missing values | 0 in both source files |
| Training and test feature shapes | 125,973 × 41 and 22,544 × 41 |
| Decision Tree confusion matrix | Reproduced |
| Random Forest confusion matrix | Reproduced |
| Generated visualizations | 3/3 verified |

The verifier compares exact matrix counts with the reference run. Using different dataset versions or machine learning library versions may change results. Training time is not asserted.

## Limitations and Future Work

- NSL-KDD is a historical benchmark, not a representative capture of every modern network. The experiment is an offline evaluation, not a real-time, production intrusion detection system.
- The binary target does not distinguish individual attack categories. Aggregate recall does not establish true zero-day detection capability.
- The original encoder is fitted on the combined training/test categorical values, rather than only training data. In these supplied files the test categorical vocabularies are subsets of the training vocabularies, so they introduce no new category mapping; nevertheless, a training-only preprocessing pipeline with unknown-category handling is better practice.
- Tree-based models generally do not require feature scaling; standardization is retained to reproduce the original methodology.
- Both models use fixed seeds and mostly default parameters, with no cross-validation or hyperparameter optimization. A single experiment cannot establish universal superiority for either classifier.
- The considerable false-negative counts demonstrate the need for further tuning, per-attack analysis and validation on modern datasets before any operational deployment.

Future research could investigate training-only pipelines, one-hot encoding, class weighting, threshold sensitivity, per-attack-type evaluation, more recent benchmarks, and additional model families.

## Academic Background

- **Author:** Hasan IDRIS
- **University:** Central State University
- **Department:** Mathematics and Computer Science
- **Program:** B.S. in Computer Science
- **Course:** CPS 3300-01 – Cyber Security II
- **Instructor:** Dr. Emdad Ahmed
- **Semester:** Spring 2026
- **Project Type:** Semester-Long Research Project
- **Completion Date:** April 19, 2026
- **Original Research Topic:** Machine Learning-Based Intrusion Detection Systems: Evaluating Predictive Models on Network Traffic Data

## References

- Tavallaee, M., Bagheri, E., Lu, W., & Ghorbani, A. A. (2009). *A detailed analysis of the KDD CUP 99 data set.* IEEE Symposium on Computational Intelligence for Security and Defense Applications. https://doi.org/10.1109/CISDA.2009.5356528
- [UNB Canadian Institute for Cybersecurity – ISCX NSL-KDD Dataset](https://www.unb.ca/cic/datasets/nsl.html)
- [HoaNP/NSL-KDD-DataSet](https://github.com/HoaNP/NSL-KDD-DataSet) — the dataset mirror cited in the original project report.
- Pedregosa, F., et al. (2011). *Scikit-learn: Machine learning in Python.* Journal of Machine Learning Research, 12, 2825–2830.

## Copyright and License

**Copyright © 2026 Hasan IDRIS. All Rights Reserved.**

No open-source license is granted for the author's original contributions to this project. Except as permitted by applicable law or the platform's terms, reproduction, modification, distribution, or commercial use of these contributions requires prior written permission from the copyright holder.

Any third-party material remains subject to its respective rights and license terms.
