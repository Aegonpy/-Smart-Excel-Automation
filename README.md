# Smart Excel Automation

A Python-based project for automated student data cleaning, validation, analysis, and Excel report generation using Pandas and NumPy.

## Project Overview

Smart Excel Automation is designed to simplify student data management by automatically processing CSV files, identifying invalid records, analyzing student performance, and generating organized Excel reports.

## Features

- Read student data from CSV files.
- Validate required columns.
- Convert Age and Score columns into numeric values.
- Remove duplicate records.
- Detect missing and invalid data.
- Separate valid and invalid records.
- Identify the reasons for invalid records.
- Calculate student statistics.
- Analyze average scores by city.
- Identify the top 5 students.
- Generate organized Excel reports with multiple sheets.

## Technologies Used

- Python
- Pandas
- NumPy
- OpenPyXL

## Project Structure

```text
Smart-Excel-Automation/
│
├── Data/
│   └── students.csv
│
├── Reports/
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/Aegonpy/Smart-Excel-Automation.git
```

2. Navigate to the project directory:

```bash
cd Smart-Excel-Automation
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Place your CSV file inside the `Data` directory and run:

```bash
python main.py
```

The program will process the data and generate Excel reports inside the `Reports` directory.

## Output Reports

The project generates Excel files containing:

- Cleaned student data
- Overall statistics
- City-based statistics
- Top 5 students
- Qualified students
- Invalid records and their error reasons
## Screenshots

### Overall Statistics
![Overall Statistics](screenshots/statistics.png)

### City Statistics
![City Statistics](screenshots/city_statistics.png)

## Data Validation Rules

- Age must be between 18 and 30.
- Score must be between 0 and 100.
- Duplicate records are removed.
- Missing and invalid values are identified and handled.

## Note

This project is developed for educational purposes. Use sample or synthetic student data when sharing the project publicly.

---

**Author:** Aegon

**Project:** Smart Excel Automation
