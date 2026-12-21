# Responsible MLOps Governance and Ethics

## 1. Governance and Accountability

| Area | Control or Responsibility |
|---|---|
| Data owner | Student researcher for synthetic prototype |
| Model owner | Student researcher for synthetic prototype |
| Prototype reviewer | Student researcher acting as self-reviewer |
| Institutional approval authority | To be designated by institution for real deployment |
| Permitted use | Synthetic academic testing and MLOps evaluation |
| Prohibited use | Real grading, admissions, discipline and automatic intervention |
| Privacy | No real student personal information permitted in public package |
| Input validation | Reject invalid ranges, missing fields and unexpected fields |
| Package integrity | Reject model artifact with incorrect SHA-256 |
| Quality control | Block readiness if model quality requirements fail |
| Access control | Full institutional role-based access remains future work |
| Retention | Retain controlled synthetic artifacts for reproducibility; review temporary copies |

## 2. Representation and Fairness

The dataset was intentionally balanced across Low, Medium
and High risk classes. This helps test classification behaviour
but does not represent actual student risk distributions.

The model is trained on synthetic reference labels generated
using predefined rules. Therefore, this experiment cannot
demonstrate demographic fairness or reliable prediction
of real student outcomes.

## 3. Foreseeable Harm and Misuse

| Risk | Possible Harm | Required Mitigation |
|---|---|---|
| High Risk false negative | Student needing support may be overlooked | Evaluate High Risk Recall and require human review |
| False positive | Student may be incorrectly identified as High Risk | Review academic evidence before intervention |
| Synthetic data limitations | Strong test performance may not generalise | Restrict model to prototype testing |
| Invalid input | Misleading prediction from incorrect academic values | Reject input through inference contract |
| Model integrity failure | Wrong or modified model may be used | Verify checksum before model loading |
| Unauthorised real-data use | Privacy exposure | Reject public use of real student records |

## 4. Human Oversight

The AI model is designed to support academic review rather
than replace lecturer or academic advisor decisions.

In a future real-world deployment, a qualified academic
staff member must verify the relevant student indicators
and review model recommendations before acting on them.

This is a proposed governance requirement rather than
an implemented human-review interface.

## 5. Violation and Escalation Response

If the model fails the primary or critical quality threshold,
it must not be approved for subsequent integration until
the issue is reviewed and corrected.

If an inference input violates the contract, the request must
be rejected and no prediction should be accepted.

If the model checksum does not match the registry, the
artifact must not be loaded.

If real student personal information is proposed for the
public dataset, the change must be rejected and referred
for a separate institutional governance review.

## 6. Approval Boundaries

Technical test results and self-review do not constitute
formal institutional approval.

The prototype may be considered for later development
only within its documented synthetic-data scope.
