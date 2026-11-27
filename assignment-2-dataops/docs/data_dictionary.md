# Data Dictionary

## 1. Overview

This data dictionary describes the fields used in the Synthetic Student Academic Risk Dataset for the AI-Assisted Student Academic Performance Risk Identification System.

The purpose of the dataset is to support controlled data ingestion, preprocessing, automated quality validation and risk classification testing.

| **Item**            | **Description** |
| ------------------- | --------------- |
| **Schema Version**  | 1.0.0           |
| **Dataset Type**    | Synthetic       |
| **Primary Key**     | `student_id`    |
| **Target Variable** | `risk_label`    |

## 2. Field Definitions

| Field Name | Data Type | Required | Allowed Values | Description |
|---|---|---|---|---|
| student_id | String | Yes | STU followed by at least 3 digits | Unique synthetic student identifier |
| attendance_rate | Float | Yes | 0–100 | Percentage of classes attended |
| assessment_average | Float | Yes | 0–100 | Average score from current academic assessments |
| assignment_completion_rate | Float | Yes | 0–100 | Percentage of assignments completed |
| previous_average | Float | Yes | 0–100 | Average academic performance from the previous reporting period |
| missing_assignments | Integer | Yes | 0–20 | Number of missing assignments |
| risk_label | String | Yes | Low, Medium, High | Synthetic academic risk classification |

## 3. Data Semantics

### 3.1 Student Identifier

`student_id` represents a unique simulated student. It is not linked to any real student's identity. Duplicate identifiers are not allowed.

### 3.2 Attendance Rate

`attendance_rate` represents the percentage of attended classes during the reporting period.

### 3.3 Assessment Average

`assessment_average` represents the student's average assessment score on a scale from 0 to 100.

### 3.4 Assignment Completion Rate

`assignment_completion_rate` measures the percentage of required assignments completed.

### 3.5 Previous Average

`previous_average` represents the academic average for the preceding reporting period. It is used to identify performance declines.

### 3.6 Missing Assignments

`missing_assignments` represents the number of outstanding assignments during the reporting period.

### 3.7 Risk Label

`risk_label` is a synthetic reference label calculated from predetermined academic risk rules.

The label supports pipeline testing and is not an independently validated indicator of actual student performance risk.

## 4. Risk Classification Rules

**High Risk** is assigned when any of the following conditions is met:

- Attendance rate below 70%.
- Assessment average below 50%.
- Three or more missing assignments.

**Medium Risk** is given if none of the High Risk conditions are present and one or more of the following are present:

- Attendance rate below 85%.
- Assessment average below 65%.
- Assignment completion rate below 80%.
- At least one missing assignment.
- Assessment average is at least 10 percentage points below the previous average.

**Low Risk** is assigned when there are neither High Risk nor Medium Risk conditions.

High Risk is more important than Medium Risk.

These thresholds are not academic policies, but assumptions that can be used to test reproducible synthetic data for these projects.

## 5. Data Quality Constraints

Each of the seven fields must be filled in and must have valid values.Null values, duplicate stdeunt identifieers, unexpected columns, invalid data fromats and values outside the permitted ranges are not allowed.

The 'risk label' recorded should correspond  to the documentation of the classification rule for the student's academic indicators.

Processing the raw source shall not alter its content.

The ingestion process should reject the dataset if there are invalid values or if the dataset does not meet the data contract. The dataset should only be reprocessed when the problems has been resolved and the validation repeated.

This is demonstrate in the controlled failure test by setting an attendance rate of 120 which is outside of the 0 to 100 range and is not accepted.

## 6. Sensitive Data Classification

No attempt to include real student data has been made in the dataset submitted.

In real academic setting, student ID, attendance and assessment data would need to be suitably protected.

Where used with real student records, the institution would have to determine a suitable lawful basis for processing, restriction on access, retention and institutional approval.

## 7. Data Ownership and Governance

The researcher is to ensure the synthetic dataset is maintained as well as technical documentaion and record of dataset versions.

The researcher is also the one revieweing proposed changes for this academic prototype. This self reveiw is not considered to be a formal university approval.

In an actual deployment, the academic institution would have to designate an authorised data owner and data steward.

Modifications to the schema, field constraints, risk label definitaions or data generation rules should be examined and documented prior to the approval of a new dataset release.

The result of the reveiw is documented with the reason in 'docs/change_record.md'

## 8. Version Control

The default schema version is `1.0.0`.

releases of datasets are independent of schema releases. Releases 1.0.0 includes 120 synthetic records adn release 1.1.0 includes 123 records.

The updated release introduce three new records but does not alter fields, data types or validation rules. Thus, the schema version is still '1.0.0'.

Major schema version changes such as removal of a requried field or changing the meaning of an existing field will be implemented with a major schema version change and will be subject to a aseparet  reveiw.

The release of teh dataset and the versions of schemas are documented in the dataset manidfest.

## 9. Limitations

The synthetic dataset is designed for academic testing purposes only and is not representative of the actual performance of any students at any school.

The dataset met all of the documented data quality checks but the above results do not necessarily means that the academic risk classification rules are fair, accurate or effective in practice.

The dataset was purposefully7divided into three levels of risk and may not match the distribution of academic risks in actual students.

Thus, it is important to note that the dataset should not be considered as a data source for actual academic decisions without further validation, representative data and institutional governance.
