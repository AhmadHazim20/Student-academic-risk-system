# 1. Data Scope and Requirements

## 1.1 Project Title

AI-Assisted Student Academic Performance Risk Identification System

## 1.2 Data Purpose

The aim of the dataset is to serve as a resource for building and testing a system based on AI that can identify students at risk of underachivement.

Academic risk classification is achieved through the use of the systems academic indicators such as attendance, assessment, results and assignment completion or submission. Three categories are used for classification which are low, medium and high risk.

## 1.3 Data Source

This project will involve working with a synthetic dataset of student academic performances for educational testing purpose.

The dataset will include some not realistic actual student data. This will help preserve a students's privacy and will make it possible to test valid and invalid data in a controlled manner.

The raw dataset will remain intact an untouched prior to preprocessing in order to facilitate data lineage ad reproducibility.

## 1.4 Data Ownership and Consumers

| Role | Responsibility |
|---|---|
| Data Owner | Academic institution (proposed role in a real deployment) |
| Data Steward | System Administrator |
| Data Engineer | Responsible for dataset generation, validation, preprocessing and versioning |
| Lecturer | Reviews student academic indicators and risk recommendations |
| Academic Advisor | Reviews students who may require academic support |
| AI Developer | Uses validated data for model development and testing |

For this prototype, the student researcher is responsible for generating and managing the synthetic dataset.

## 1.5 Permitted Data Use

The dataset is designed for academic research. development and prototype applications,  validation and test for DataOps.

May be used for ingestion, preprocessing, data quality checks, risk classifications and reproducibility.

Noe real academic, disciplinary or admission decisions should be based on the dataset. No real student information should be published in the public repository.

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

The baseline dataset represent one academic reporting period, one record for each simulated student.

Percentage must be in the range of 0 to 100 in percentage. Required value cannot be null, they must be identified during validation as missing or invalid.

A fixed random seed will be used for the reproducibility generating synthetic records. The data will comprise of various risk categories and typical failure cases.

It cannot show real student behaviour, differences between institutions, fairness of the demographics or real worlds predictive accuracy. Before deployment for operation, further validation with appropriate authorised real data is requried.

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

## 1.11 Expected DataOps Outcome

The desired product is a data foundation for the student academic risk system that is controlled and reproducible using AI.

Preserve raw data, validate academic records, tranform, consistent valid inputs, detect controlled failures and generate documenatation for identification and traceability of datasets.

Changes in data will be subjected to documentaed review perior to acceptance. Any changes that are invalid or not ethical are to be rejected.
