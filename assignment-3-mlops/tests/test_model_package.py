
import sys
import json
import hashlib
import unittest
import subprocess
import tempfile
import io
from pathlib import Path
from datetime import datetime, timezone

import joblib
import pandas as pd
from sklearn.metrics import f1_score, recall_score

ROOT = Path(__file__).resolve().parents[1]
DATASET = (
    ROOT.parent / "assignment-2-dataops"
    / "data/processed/controlled_dataset_v1.1.0.csv"
)

sys.path.insert(0, str(ROOT / "src"))
from predict import verify_model_checksum


class ModelPackageTests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.registry = json.loads(
            (ROOT / "metadata/selected_model.json").read_text()
        )
        cls.contract = json.loads(
            (ROOT / "metadata/inference_contract.json").read_text()
        )
        cls.config = json.loads(
            (ROOT / "configs/train.json").read_text()
        )
        cls.model_path = ROOT / cls.registry["model_artifact"]
        cls.command = [
            sys.executable,
            str(ROOT / "src/predict.py")
        ]

    def run_inference(self, payload):
        return subprocess.run(
            self.command,
            input=json.dumps(payload),
            text=True,
            capture_output=True,
            cwd=ROOT
        )

    def valid_payload(self):
        return {
            "attendance_rate": 82.0,
            "assessment_average": 68.0,
            "assignment_completion_rate": 90.0,
            "previous_average": 72.0,
            "missing_assignments": 0
        }

    def test_01_clean_model_loading(self):
        """Model must load in a separate Python process."""

        code = r"""
import sys
import json
import hashlib
import joblib
from pathlib import Path

root = Path(sys.argv[1])
registry = json.loads(
    (root / "metadata/selected_model.json").read_text()
)
model_path = root / registry["model_artifact"]

actual = hashlib.sha256(
    model_path.read_bytes()
).hexdigest()

assert actual == registry["model_sha256"]

model = joblib.load(model_path)
assert hasattr(model, "predict")

print("MODEL_LOAD_OK")
"""

        result = subprocess.run(
            [sys.executable, "-c", code, str(ROOT)],
            capture_output=True,
            text=True,
            cwd=ROOT
        )

        self.assertEqual(
            result.returncode, 0,
            result.stderr
        )
        self.assertIn("MODEL_LOAD_OK", result.stdout)

    def test_02_valid_input_output_contract(self):
        """Valid input must produce contract-compliant output."""

        result = self.run_inference(self.valid_payload())

        self.assertEqual(
            result.returncode, 0,
            result.stderr
        )

        output = json.loads(result.stdout)

        self.assertEqual(
            set(output),
            {"risk_label", "model_version"}
        )

        self.assertIn(
            output["risk_label"],
            self.contract["output"]["risk_label_values"]
        )

        self.assertEqual(
            output["model_version"],
            self.registry["model_version"]
        )

    def test_03_invalid_inputs_rejected(self):
        """Invalid inputs must be safely rejected."""

        valid = self.valid_payload()

        invalid_cases = []

        # Out-of-range academic indicator
        bad_range = dict(valid)
        bad_range["attendance_rate"] = 120
        invalid_cases.append(bad_range)

        # Missing required input
        missing = dict(valid)
        del missing["assessment_average"]
        invalid_cases.append(missing)

        # Unexpected personal-data field
        unexpected = dict(valid)
        unexpected["email"] = "synthetic@example.invalid"
        invalid_cases.append(unexpected)

        for payload in invalid_cases:
            with self.subTest(payload=payload):
                result = self.run_inference(payload)

                self.assertNotEqual(
                    result.returncode, 0
                )
                self.assertIn(
                    "REJECTED",
                    result.stderr
                )

    def test_04_minimum_model_quality(self):
        """Recompute test metrics from saved model and split."""

        self.assertTrue(DATASET.is_file())

        actual_sha = hashlib.sha256(
            DATASET.read_bytes()
        ).hexdigest()

        self.assertEqual(
            actual_sha,
            self.registry["dataset_sha256"]
        )

        split = json.loads(
            (ROOT / "experiments/split_manifest.json")
            .read_text()
        )

        self.assertEqual(
            actual_sha,
            split["dataset_sha256"]
        )

        test_ids = split["test_ids"]
        train_ids = set(split["train_ids"])
        val_ids = set(split["validation_ids"])

        self.assertEqual(
            len(test_ids),
            len(set(test_ids))
        )
        self.assertTrue(
            set(test_ids).isdisjoint(train_ids | val_ids)
        )

        df = pd.read_csv(DATASET).set_index("student_id")
        self.assertTrue(df.index.is_unique)
        self.assertTrue(set(test_ids).issubset(set(df.index)))

        test_df = df.loc[test_ids]

        X = test_df[self.config["features"]]
        y = test_df[self.config["target"]]

        # Verify checksum before loading saved artifact
        verify_model_checksum(
            self.model_path,
            self.registry["model_sha256"]
        )

        model = joblib.load(self.model_path)
        pred = model.predict(X)

        macro_f1 = float(
            f1_score(
                y, pred,
                average="macro",
                zero_division=0
            )
        )

        high_recall = float(
            recall_score(
                y == "High",
                pred == "High",
                zero_division=0
            )
        )

        thresholds = self.config["prototype_thresholds"]

        self.assertGreaterEqual(
            macro_f1, thresholds["macro_f1"],
            "Primary Macro F1 threshold failed."
        )
        self.assertGreaterEqual(
            high_recall, thresholds["high_risk_recall"],
            "High Risk Recall threshold failed."
        )

        self.assertAlmostEqual(
            macro_f1,
            self.registry["primary_metric"]["test_value"]
        )
        self.assertAlmostEqual(
            high_recall,
            self.registry["critical_metric"]["test_value"]
        )

    def test_05_controlled_checksum_failure(self):
        """A deliberately corrupted copy must be rejected."""

        original_bytes = self.model_path.read_bytes()
        self.assertGreater(len(original_bytes), 0)

        with tempfile.TemporaryDirectory() as tmp:
            corrupted_path = Path(tmp) / "corrupted.joblib"

            # Corrupt a COPY, not the original artifact
            data = bytearray(original_bytes)
            data[-1] ^= 1
            corrupted_path.write_bytes(data)

            with self.assertRaisesRegex(
                ValueError,
                "Model checksum mismatch"
            ):
                verify_model_checksum(
                    corrupted_path,
                    self.registry["model_sha256"]
                )


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(
        ModelPackageTests
    )

    output = io.StringIO()
    result = unittest.TextTestRunner(
        stream=output,
        verbosity=2
    ).run(suite)

    print(output.getvalue())

    failed = {}

    for case, message in result.failures + result.errors:
        failed[case._testMethodName] = message

    test_names = sorted(
        name for name in dir(ModelPackageTests)
        if name.startswith("test_")
    )

    records = [
        {
            "test": name,
            "status": "FAIL" if name in failed else "PASS",
            "diagnostic": failed.get(name, "")
        }
        for name in test_names
    ]

    evidence = {
        "timestamp_utc": datetime.now(
            timezone.utc
        ).isoformat(),
        "model_version": json.loads(
            (ROOT / "metadata/selected_model.json").read_text()
        )["model_version"],
        "tests_run": result.testsRun,
        "failures": len(result.failures),
        "errors": len(result.errors),
        "overall_status": (
            "PASS" if result.wasSuccessful() else "BLOCKED"
        ),
        "tests": records
    }

    evidence_path = ROOT / "evidence/model_quality_gate.json"
    evidence_path.parent.mkdir(
        parents=True, exist_ok=True
    )
    evidence_path.write_text(
        json.dumps(evidence, indent=2)
    )

    print("Evidence:", evidence_path)
    print("Overall:", evidence["overall_status"])

    sys.exit(0 if result.wasSuccessful() else 1)
