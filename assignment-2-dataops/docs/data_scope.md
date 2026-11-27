# 1. Data Scope and Requirements

## 1.1 Project Title

AI-Assisted Student Academic Performance Risk Identification System

## 1.2 Data Purpose

The aim of this dataset is to facilitate the development and testing of an AI supported system for the identification of students who are at risk of poor performance.

Academic measures include attendance, assessment and assignment completion. The indicators are used to categorise the simulated students records intro three academic risk categories which are low, medium and high risk.

The risk calssifications are designed to help lectruers and academic advisors to consider stdeunst whose academic needs might be greater and who may require further support. The system is not designed to automatically make academic decisions.

## 1.3 Data Source

The student academic performance dataset is synthetic and has been developed for educational testing pruposes.

The data in the dataset are simulated academic records and not the actual data collected from academic subjects. This serves to maintain the privacy of the students and anables teh data pipeline to be tested with controlled academic indicators.

The original data is stored and not changed during the preprocessing, so the origin of the data can be determined and the data transfomation can be reproduced.

## 1.4 Data Ownership and Consumers

| Role | Responsibility |
|---|---|
| Data Owner | Academic institution (proposed role in a real deployment) |
| Data Steward | System Administrator |
| Data Engineer | Responsible for dataset generation, validation, preprocessing and versioning |
| Lecturer | Reviews student academic indicators and risk recommendations |
| Academic Advisor | Reviews students who may require academic support |
| AI Developer | Uses validated data for model development and testing |

In the present prototype for the academic setting, the student researcher is tasked with developing, maintaining and assessing the synthetic data. The following institutional roles are descriptions of roles appropriate if the system were to be developed for actual use in an academic setting. These are not real world appointments or approvals of this prototype.

## 1.5 Permitted Data Use

The data set is for research, prototype development, data validation and dataops testing.

It can be used for testing data ingestion, data preprocessing, automated quality checks, synthetic risk classification and reproducing risks.

The Data Set should not be used for actual student grading, discipline, admissions or other academic decisions. The publicly shared repository should not contain any actual student information.

## 1.6 Required Data Fields

| Field | Data Type | Description |
|---|---|---|
| student_id | String | Unique synthetic student identifier |
| attendance_rate | Float | Attendance percentage from 0 to 100 |
| assessment_average | Float | Average assessment score from 0 to 100 |
| assignment_completion_rate | Float | Percentage of completed assignments |
| previous_average | Float | Previous academic performance average |
| missing_assignments | Integer | Number of incomplete or missing assignments |
| risk_label | String | Reference risk category: Low, Medium or High |

These fields form the proposed baseline schema. Detailed validation rules will be specified in the data contract.

## 1.7 Target Label Definition

The target field is `risk_label`, which represents a student's simulated academic risk category.

For this prototype, risk labels will be generated using predefined rules:

| Risk Category | Proposed Rule |
|---|---|
| High | Attendance below 70%, or assessment average below 50%, or at least 3 missing assignments |
| Medium | If not High: attendance below 85%, assessment average below 65%, assignment completion below 80%, at least 1 missing assignment, or a performance decline of at least 10 percentage points |
| Low | None of the High or Medium conditions apply |

These thresholds are **prototype assumptions**, not officially validated institutional policies. High-risk conditions take priority over medium-risk conditions.

The labels are synthetic reference labels for pipeline testing. They are not independently verified measures of actual student academic risk.

## 1.8 Data Assumptions and Limitations

The baseline dataset is one academic reporting period for one record of each student simulated.

Percentages must be in the range of 0 to 100. Data validation will identify missing or incorrect required data.

A random seed of 42 was set for the baseline synthetic dataset. The original data set consists of 120 records; subsequent release has 123 records in which three synthetic records were added.

The saved raw data sets can be reprocessed using the same pipeline, to verify reproducibility. But to regenerate the original data generation from the random seed would also require the original data generation code and its dependencies.

As this is a synthetic dataset, it is not possible to show actual student behaviour, institutional differences, demographic fairness or real world predictive accuracy. Before deployment to the real world, such further evaluation with representative and properly authorized academic data would be required.

## 1.9 Relationship to Assignment 1 Requirements


| Assignment 1 ID | Requirement | DataOps Relationship |
|---|---|---|
| AC-01 | Display recommended student risk categories | Dataset contains Low, Medium and High reference labels |
| AC-02 | Display academic indicators supporting recommendations | Processed dataset retains relevant academic indicators |
| AC-04 | Reject or review invalid academic data | Ingestion rejects invalid values and controlled failure is tested |
| AC-05 | Restrict access to authorised users | Synthetic publication limits exposure; real access control remains future work |
| AC-09 | Record recommendation overrides | Dataset change history supports data accountability but does not implement override logging |

## 1.10 Relationship to Assignment 1 Risks

| Risk ID | Assignment 1 Risk | DataOps Control |
|---|---|---|
| R1 | Incorrect academic data | Schema validation, missing-value checks and range validation |
| R2 | False Negative | Document class distribution and limitations of synthetic labels |
| R4 | Unauthorised Access | Prohibit real student information from the public dataset |
| R5 | Model Drift | Record dataset versions and distribution statistics to support future monitoring |
| R7 | Untraceable Model Changes | Maintain dataset release IDs, checksums, transformation identifiers and lineage |

The DataOps controls are used to manage risks of data quality and traceability in the existing prototype. But they are not 100% effective at risk reduction, with potential pitfalls of false negative predictions, model drift, or unauthorised access in real deployment. Other tests, monitoring and security measures would need to be put in place before the system could be implemented with real student data.

## 1.11 Expected DataOps Outcome

The project is anticipated to develop a data foundation that can be controlled and reproduced to support the AI Assisted Student Academic Performance Risk Identification System.

In addition to maintaining the original data set, the DataOps pipeline validates the academic records against the data contract, and transforms the valid data to a processed data set. It also identifies bad inputs and logs the version of a dataset, its checksum and its lineage.

The suggested changes to data sets should be reviewed and documented before being accepted. Modifications that would be incompatible with the data contract or raise unwarranted privacy concerns should be disallowed.

The DataOps package should include everything needed to replicate the data processing steps and create the resulting data sets so another engineer, if needed, can do the same.
