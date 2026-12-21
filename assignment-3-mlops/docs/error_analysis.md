# Error and Failure-Case Analysis

## 1. Evaluation Context

Selected model: Logistic Regression
Test records: 19
High Risk false negatives on test set: 0

The cases below are controlled boundary scenarios.
They must not be described as observed test-set errors
unless an actual prediction mismatch occurred.

## S1 — High Risk attendance threshold

- Expected: High
- Predicted: Low
- Observed result: FAILURE
- Potential harm: Missing a student whose attendance falls below 70%.
- Mitigation: Check boundary behaviour and review attendance evidence.

## S2 — High Risk assessment threshold

- Expected: High
- Predicted: Medium
- Observed result: FAILURE
- Potential harm: Missing a student with an assessment average below 50.
- Mitigation: Evaluate low-assessment cases and require academic review.

## S3 — High Risk missing assignments threshold

- Expected: High
- Predicted: Low
- Observed result: FAILURE
- Potential harm: Missing a student with three outstanding assignments.
- Mitigation: Test the missing-assignment rule and require human review.

## 5. Interpretation

Passing these controlled tests does not prove that
all possible classification errors have been eliminated.
The dataset is small and synthetically generated.
Further evaluation would be required for real students.