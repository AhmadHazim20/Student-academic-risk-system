
import sys
import json
import math
import hashlib
from pathlib import Path

import joblib
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

REGISTRY_PATH = ROOT / "metadata/selected_model.json"
CONTRACT_PATH = ROOT / "metadata/inference_contract.json"


def load_metadata():
    registry = json.loads(
        REGISTRY_PATH.read_text(encoding="utf-8")
    )
    contract = json.loads(
        CONTRACT_PATH.read_text(encoding="utf-8")
    )
    return registry, contract


def validate_input(payload, contract):
    if not isinstance(payload, dict):
        raise ValueError("Input must be a JSON object.")

    input_contract = contract["input"]
    required = input_contract["required_fields"]

    if set(payload.keys()) != set(required):
        raise ValueError(
            "Input fields do not match the inference contract."
        )

    for field in required:
        value = payload[field]
        rules = input_contract["fields"][field]

        if isinstance(value, bool):
            raise ValueError(f"Invalid type for {field}")

        if rules["type"] == "integer":
            if not isinstance(value, int):
                raise ValueError(f"{field} must be an integer")
        else:
            if not isinstance(value, (int, float)):
                raise ValueError(f"{field} must be numeric")

        if not math.isfinite(float(value)):
            raise ValueError(f"{field} must be finite")

        if not (
            rules["minimum"] <= value <= rules["maximum"]
        ):
            raise ValueError(
                f"{field} is outside the permitted range"
            )

    return pd.DataFrame(
        [[payload[field] for field in required]],
        columns=required
    )


def verify_model_checksum(model_path, expected_checksum):
    actual = hashlib.sha256(
        model_path.read_bytes()
    ).hexdigest()

    if actual != expected_checksum:
        raise ValueError(
            "Model checksum mismatch. Package rejected."
        )


def predict(payload):
    registry, contract = load_metadata()

    model_path = ROOT / registry["model_artifact"]

    # Validate input before executing inference.
    features = validate_input(payload, contract)

    # Never load an artifact that fails integrity checking.
    verify_model_checksum(
        model_path,
        registry["model_sha256"]
    )

    # Only load trusted artifacts from this project.
    model = joblib.load(model_path)

    prediction = str(model.predict(features)[0])

    allowed = contract["output"]["risk_label_values"]

    if prediction not in allowed:
        raise ValueError(
            "Model output violates inference contract."
        )

    return {
        "risk_label": prediction,
        "model_version": registry["model_version"]
    }


if __name__ == "__main__":
    try:
        payload = json.load(sys.stdin)
        result = predict(payload)
        print(json.dumps(result))

    except Exception as exc:
        print(
            json.dumps({
                "status": "REJECTED",
                "error": str(exc)
            }),
            file=sys.stderr
        )
        sys.exit(2)
