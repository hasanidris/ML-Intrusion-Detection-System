"""Supplemental reproduction check for the unchanged academic source.

Run from the repository root:
    python scripts/verify_experiment.py
or supply the original data directory:
    python scripts/verify_experiment.py --data-dir /path/to/data
"""
import argparse
import hashlib
import os
from pathlib import Path
import runpy
import shutil
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "src" / "main.py"
EXPECTED_FILES = {
    "KDDTrain+.txt": "1b86d2f957b33082081bba410fe129b475efebcc13c9014c3f447c8271aadf95",
    "KDDTest+.txt": "fa46b0935342616aa83b7c2578db355b6a7aaabbc492248172c7a1e8b7ab8f84",
}
EXPECTED_MATRICES = {
    "Decision Tree": [[9421, 290], [4477, 8356]],
    "Random Forest": [[9433, 278], [4892, 7941]],
}
PLOTS = ("figure1_dt_matrix.png", "figure2_rf_matrix.png", "figure3_feature_importance.png")

def require(condition, message):
    if not condition:
        raise AssertionError(message)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=ROOT / "data")
    args = parser.parse_args()
    data = args.data_dir.resolve()
    for name, expected in EXPECTED_FILES.items():
        p = data / name
        if not p.is_file():
            raise FileNotFoundError(f"Missing {p}. See data/README.md.")
        actual = hashlib.sha256(p.read_bytes()).hexdigest()
        if actual == expected:
            print(f"PASS: {name} SHA-256")
        else:
            print(f"NOTE: {name} byte checksum differs; checking logical shape and outcomes.")

    # Non-interactive plotting; the original file is executed unchanged.
    os.environ["MPLBACKEND"] = "Agg"
    import numpy as np
    import pandas as pd
    import sklearn
    from sklearn.metrics import confusion_matrix

    for name, shape, normal, attack in (
        ("KDDTrain+.txt", (125973, 43), 67343, 58630),
        ("KDDTest+.txt", (22544, 43), 9711, 12833),
    ):
        frame = pd.read_csv(data / name, header=None)
        require(frame.shape == shape, f"{name}: unexpected shape")
        require(not frame.isna().any().any(), f"{name}: missing data")
        require(int((frame[41] == "normal").sum()) == normal, f"{name}: normal count")
        require(int((frame[41] != "normal").sum()) == attack, f"{name}: attack count")
    print("PASS: dataset dimensions, class counts and no missing values")
    print(f"scikit-learn version: {sklearn.__version__}")

    original_cwd = Path.cwd()
    with tempfile.TemporaryDirectory(prefix="mlids-verify-") as temp:
        working = Path(temp)
        for name in EXPECTED_FILES:
            shutil.copyfile(data / name, working / name)
        try:
            os.chdir(working)
            variables = runpy.run_path(str(SOURCE), run_name="__main__")
        finally:
            os.chdir(original_cwd)
        require(variables["X_train"].shape == (125973, 41), "Training feature shape")
        require(variables["X_test"].shape == (22544, 41), "Testing feature shape")
        for label, key in (
            ("Decision Tree", "dt_predictions"), ("Random Forest", "rf_predictions")
        ):
            y_pred = variables[key]
            require(len(y_pred) == 22544 and set(np.unique(y_pred)) <= {0, 1},
                    f"{label}: prediction shape or label")
            matrix = confusion_matrix(variables["y_test"], y_pred, labels=[0, 1])
            require(matrix.tolist() == EXPECTED_MATRICES[label],
                    f"{label}: reproduced matrix differs; check dataset and requirements.txt versions. "
                    f"Actual: {matrix.tolist()}")
            print(f"PASS: {label} confusion matrix {matrix.tolist()}")
        for name in PLOTS:
            p = working / name
            require(p.is_file() and p.stat().st_size > 0, f"Missing plot {name}")
        print("PASS: all three visualizations generated")
    print("All reproduction checks passed. Training time is hardware-dependent.")

if __name__ == "__main__":
    main()
