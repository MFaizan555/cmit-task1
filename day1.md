# Day 1: Dataset Preparation & Cleaning

## Project Overview

This project prepares and cleans a customer support conversation dataset for future AI and Machine Learning tasks. The goal is to understand the dataset, identify data quality issues, apply cleaning rules and generate a clean dataset.

## 1. Environment Setup

- Configured the development environment.
- Created the project directory.
- Set up Kaggle for dataset exploration and GPU availability checking.
- Prepared the Python scripts and testing environment.

## 2. Dataset Exploration

- Downloaded and explored the provided dataset.
- Examined dataset columns and data types.
- Identified missing values and potential data quality issues.
- Selected the final dataset for cleaning.

## 3. Data Cleaning

Created a Python cleaning script named `clean_data.py`, which covers:

- Handling missing values.
- Cleaning and normalizing customer messages.
- Decoding HTML entities.
- Correcting date formatting issues.
- Removing leading and trailing spaces.
- Replacing multiple consecutive spaces with a single space.

## 4. Date Validation

- Identified a day/month swapping issue in date values.
- Applied the correction.
- Created validation tests.
- Verified that the corrected dates pass the tests.

## 5. Automated Testing

Used `pytest` to validate the cleaning functionality.

```powershell
python -m pytest tests/test_clean_data.py -v
```

| Metric | Result |
|---|---|
| Tests passed | 7 |
| Tests failed | 0 |
| Status | ✅ Passed |

## 6. Generated Output

Successfully generated the cleaned dataset: `clean.csv`

## 7. Project Structure

```text
Task1/
├── clean_data.py
├── clean.csv
├── day1.md
├── recovery-log.md
└── tests/
    └── test_clean_data.py
```

## 8. Key Learnings

- Understanding dataset structure and data quality.
- Applying practical data cleaning techniques with Pandas.
- Handling missing values and HTML entities.
- Validating and correcting dates.
- Writing automated tests with Pytest.
- Documenting progress in Markdown.

## 9. Next Steps

- Review the cleaned dataset.
- Verify the final cleaning script.
- Maintain project documentation.
- Continue with the next assigned task.

---

**Day 1 Status:**  Dataset cleaning and validation successfully completed.