
import sys
import json
import hashlib
import subprocess
from pathlib import Path
from datetime import datetime, timezone

import joblib
import pandas as pd
import sklearn
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import (
    f1_score, recall_score, accuracy_score,
    confusion_matrix, classification_report
)

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent
DATASET = (
    REPO / "assignment-2-dataops"
    / "data/processed/controlled_dataset_v1.1.0.csv"
)

def save_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(data, indent=2),
        encoding="utf-8"
    )

def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def high_recall(y, pred):
    return float(recall_score(
        y == "High", pred == "High", zero_division=0
    ))

def metrics(y, pred):
    return {
        "macro_f1": float(f1_score(
            y, pred, average="macro", zero_division=0
        )),
        "high_risk_recall": high_recall(y, pred),
        "accuracy": float(accuracy_score(y, pred))
    }

def main():
    config = json.loads(
        (ROOT / "configs/train.json").read_text()
    )

    # Verify that training source is committed.
    relative = "assignment-3-mlops/src/train.py"
    committed = subprocess.run(
        ["git", "show", f"HEAD:{relative}"],
        cwd=REPO, capture_output=True
    )
    if (committed.returncode != 0
            or committed.stdout != Path(__file__).read_bytes()):
        raise RuntimeError(
            "Commit train.py before generating final evidence."
        )

    code_commit = subprocess.check_output(
        ["git", "rev-parse", "HEAD"],
        cwd=REPO, text=True
    ).strip()

    assert DATASET.is_file(), "Assignment 2 dataset missing"
    df = pd.read_csv(DATASET)

    features = config["features"]
    target = config["target"]
    seed = config["seed"]
    thresholds = config["prototype_thresholds"]

    assert config["dataset_release"] == "1.1.0"
    assert len(df) == 123
    assert df["student_id"].is_unique
    assert not df[features + [target]].isna().any().any()
    assert set(df[target]) == {"Low", "Medium", "High"}

    dataset_sha = sha256(DATASET)

    # Reproduce the Step 2 split.
    train_df, temp_df = train_test_split(
        df, test_size=0.30,
        random_state=seed, stratify=df[target]
    )
    val_df, test_df = train_test_split(
        temp_df, test_size=0.50,
        random_state=seed, stratify=temp_df[target]
    )

    ids = [
        set(part["student_id"])
        for part in [train_df, val_df, test_df]
    ]
    assert ids[0].isdisjoint(ids[1])
    assert ids[0].isdisjoint(ids[2])
    assert ids[1].isdisjoint(ids[2])

    save_json(
        ROOT / "experiments/split_manifest.json",
        {
            "seed": seed,
            "dataset_release": "1.1.0",
            "dataset_sha256": dataset_sha,
            "train_ids": sorted(ids[0]),
            "validation_ids": sorted(ids[1]),
            "test_ids": sorted(ids[2])
        }
    )

    X_train, y_train = train_df[features], train_df[target]
    X_val, y_val = val_df[features], val_df[target]

    models = {
        "Logistic Regression": Pipeline([
            ("scaler", StandardScaler()),
            ("classifier", LogisticRegression(
                max_iter=2000, random_state=seed
            ))
        ]),
        "Decision Tree": DecisionTreeClassifier(
            max_depth=5,
            min_samples_leaf=2,
            random_state=seed
        )
    }

    run_id = datetime.now(timezone.utc).strftime(
        "A3-%Y%m%dT%H%M%SZ"
    )

    scores = {}
    records = []

    for name, model in models.items():
        model.fit(X_train, y_train)
        pred = model.predict(X_val)
        score = metrics(y_val, pred)
        scores[name] = score

        records.append({
            "experiment_run_id": run_id,
            "model": name,
            "split": "validation",
            "dataset_release": "1.1.0",
            "seed": seed,
            **score
        })

        print(name, score)

    baseline = scores["Logistic Regression"]
    candidate = scores["Decision Tree"]

    # Prioritise High Risk Recall, then Macro F1.
    # Retain baseline when no improvement is shown.
    better = (
        candidate["high_risk_recall"]
            > baseline["high_risk_recall"]
        or (
            candidate["high_risk_recall"]
                == baseline["high_risk_recall"]
            and candidate["macro_f1"]
                > baseline["macro_f1"]
        )
    )

    selected_name = (
        "Decision Tree" if better
        else "Logistic Regression"
    )
    selected_model = models[selected_name]

    for record in records:
        record["selection_status"] = (
            "SELECTED"
            if record["model"] == selected_name
            else "REJECTED_FOR_PACKAGING"
        )
        record["selection_reason"] = (
            "Preferred under predefined validation rule"
            if record["model"] == selected_name
            else "No preferred validation improvement"
        )

    runs_path = ROOT / "experiments/experiment_runs.csv"
    runs_path.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(records).to_csv(runs_path, index=False)

    save_json(
        ROOT / "experiments/evaluation_metrics.json",
        {
            "experiment_run_id": run_id,
            "validation_scores": scores,
            "selected_model": selected_name,
            "selection_policy":
                "High Risk Recall first; Macro F1 second; "
                "retain baseline on tie"
        }
    )

    # Test set is used only AFTER model selection.
    X_test = test_df[features]
    y_test = test_df[target]
    test_pred = selected_model.predict(X_test)
    test_score = metrics(y_test, test_pred)

    class_order = ["Low", "Medium", "High"]
    matrix = confusion_matrix(
        y_test, test_pred, labels=class_order
    )

    save_json(
        ROOT / "experiments/final_test_results.json",
        {
            "experiment_run_id": run_id,
            "selected_model": selected_name,
            "dataset_release": "1.1.0",
            "evaluation_split": "test",
            "test_records": len(test_df),
            **test_score,
            "class_order": class_order,
            "confusion_matrix": matrix.tolist(),
            "classification_report": classification_report(
                y_test, test_pred,
                labels=class_order,
                output_dict=True,
                zero_division=0
            ),
            "validation_scores": scores
        }
    )

    # Controlled boundary scenarios
    cases = [
        ("S1", 69.9, 80, 100, 80, 0, "High"),
        ("S2", 95, 49.9, 100, 49.9, 0, "High"),
        ("S3", 95, 80, 75, 80, 3, "High"),
        ("S4", 84.9, 80, 100, 80, 0, "Medium"),
        ("S5", 95, 70, 100, 80, 0, "Medium")
    ]

    cols = [
        "case_id", "attendance_rate",
        "assessment_average",
        "assignment_completion_rate",
        "previous_average",
        "missing_assignments", "expected_label"
    ]

    stress = pd.DataFrame(cases, columns=cols)
    stress["predicted_label"] = selected_model.predict(
        stress[features]
    )
    stress["result"] = stress.apply(
        lambda r: (
            "PASS" if r["expected_label"]
            == r["predicted_label"] else "FAILURE"
        ),
        axis=1
    )
    stress.to_csv(
        ROOT / "experiments/stress_cases.csv",
        index=False
    )

    primary_ok = (
        test_score["macro_f1"] >= thresholds["macro_f1"]
    )
    critical_ok = (
        test_score["high_risk_recall"]
        >= thresholds["high_risk_recall"]
    )
    gate_status = (
        "PASS" if primary_ok and critical_ok else "BLOCKED"
    )

    save_json(
        ROOT / "experiments/quality_gate_results.json",
        {
            "selected_model": selected_name,
            **test_score,
            "macro_f1_threshold": thresholds["macro_f1"],
            "high_risk_recall_threshold":
                thresholds["high_risk_recall"],
            "primary_metric_pass": primary_ok,
            "critical_metric_pass": critical_ok,
            "status": gate_status
        }
    )

    # Save model artifact and registry
    model_version = "1.0.0"
    model_rel = (
        f"models/student-risk-v{model_version}/model.joblib"
    )
    model_path = ROOT / model_rel
    model_path.parent.mkdir(parents=True, exist_ok=True)

    joblib.dump(selected_model, model_path)

    save_json(
        ROOT / "metadata/selected_model.json",
        {
            "model_name": "student-academic-risk-classifier",
            "model_version": model_version,
            "algorithm": selected_name,
            "experiment_run_id": run_id,
            "dataset_release": "1.1.0",
            "dataset_schema_version": "1.0.0",
            "dataset_sha256": dataset_sha,
            "model_artifact": model_rel,
            "model_sha256": sha256(model_path),
            "training_code_commit": code_commit,
            "python_version": sys.version.split()[0],
            "sklearn_version": sklearn.__version__,
            "primary_metric": {
                "name": "macro_f1",
                "test_value": test_score["macro_f1"]
            },
            "critical_metric": {
                "name": "high_risk_recall",
                "test_value": test_score["high_risk_recall"]
            },
            "quality_gate_status": gate_status,
            "approval_status": "PENDING_MLOPS_REVIEW",
            "created_at_utc":
                datetime.now(timezone.utc).isoformat()
        }
    )

    print("\nSELECTED:", selected_name)
    print("TEST METRICS:", test_score)
    print("QUALITY GATE:", gate_status)
    print("TRAINING CODE COMMIT:", code_commit)
    print("PASS: Reproducible training completed.")

if __name__ == "__main__":
    main()
