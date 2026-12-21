# Assignment 3 — MLOps AI Engine

## Project
AI-Assisted Student Academic Performance Risk Identification System

## Dataset
Source: Assignment 2 controlled dataset release 1.1.0

Path:
`../assignment-2-dataops/data/processed/controlled_dataset_v1.1.0.csv`

This dataset contains 123 synthetic records.

## Experiment
Baseline: Logistic Regression

Candidate: Decision Tree Classifier

Split: 70% training, 15% validation, 15% testing

Seed: 42

Primary metric: Macro F1

Problem-critical metric: High Risk Recall

## Development Environment
Python 3 with dependencies in `requirements.txt`.

## Clean Execution
Run the following commands from `assignment-3-mlops/`:

```bash
python -m pip install -r requirements.txt
python src/train.py
python tests/test_model_package.py
```

Training creates experiment records, split identity,
evaluation results and the versioned model artifact.

## Independent Inference
`src/predict.py` accepts one JSON object through standard input.

It validates the input fields and model checksum before
loading the saved model.

## Important Files
- configs/train.json
- src/train.py
- src/predict.py
- tests/test_model_package.py
- experiments/experiment_runs.csv
- experiments/final_test_results.json
- metadata/selected_model.json
- metadata/inference_contract.json
- docs/model_card.md
- docs/governance.md
- docs/readiness_decision.md
- docs/ai_use_declaration.md

## Model Limitations
The dataset and labels are synthetic.

Evaluation results do not establish real-world predictive
accuracy or fairness.

The model is not authorised for actual academic decisions.

## Provenance
The model registry records the committed training source
revision. The final submitted repository commit must also
be provided with the PDF report.
