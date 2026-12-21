# Model Card — Student Academic Risk Classifier

## 1. Model Information

| Item | Description |
|---|---|
| Project | AI-Assisted Student Academic Performance Risk Identification System |
| Model Name | student-academic-risk-classifier |
| Model Version | 1.0.0 |
| Algorithm | Logistic Regression |
| Dataset Release | 1.1.0 |
| Schema Version | 1.0.0 |
| Model SHA-256 | `02d24d471046d9e6852b6e71960d04e75deca536a121611740d3e572aff4b035` |
| Model Owner | Student Researcher (academic prototype) |
| Approval Status | Pending MLOps review |

## 2. Intended Use

The model is intended to classify synthetic academic records
into Low, Medium and High risk categories for academic
prototype development and MLOps testing.

The predictions support experimental evaluation only.

## 3. Out-of-Scope Use

The model must not be used for actual student grading,
admissions, disciplinary decisions or automated academic
interventions. It is not approved for use with real student data.

## 4. Model Inputs and Outputs

The model uses five academic indicators:

- attendance_rate
- assessment_average
- assignment_completion_rate
- previous_average
- missing_assignments

The output is one of Low, Medium or High risk.

The exact requirements are defined in
`metadata/inference_contract.json`.

## 5. Evaluation Evidence

| Metric | Test Result |
|---|---:|
| Macro F1 | 1.0000 |
| High Risk Recall | 1.0000 |
| Test Records | 19 |
| High Risk Records | 6 |
| High Risk False Negatives | 0 |

Quality threshold gate: PASS

Automated model tests: PASS

These results are based on a small synthetic test dataset.

## 6. Limitations and Risks

The dataset contains artificially balanced risk categories.
Its reference labels were created using predetermined rules
rather than independently verified student outcomes.

Strong test performance does not demonstrate real-world
predictive accuracy, demographic fairness or generalisation
to actual universities.

False negative predictions may cause students requiring
academic support to be overlooked. False positives may
incorrectly identify students as requiring intervention.

## 7. Human Oversight

For any future real-world use, lecturers and academic
advisors must review risk recommendations before decisions
are made. The model must not make final academic decisions.

This oversight is a proposed requirement and is not fully
implemented in the current MLOps package.

## 8. Ownership and Approval

The student researcher is responsible for maintaining and
evaluating this synthetic prototype.

Formal institutional approval would be required for
real-world processing and deployment. No such approval
is claimed by this model card.

## 9. Reproducibility

The model artifact, dependencies, checksum and metadata
are stored in the Assignment 3 repository folder.

The training run must be linked to an exact submitted Git
commit and verified by clean execution before final approval.
