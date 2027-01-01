# Employee Payroll System

A Python command-line application that reads employee and attendance data from a CSV file, validates each record, calculates payroll, and generates payroll reports.

## Requirements

- Python 3.10 or later
- Pydantic 2

Install the dependency:

```bash
python -m pip install "pydantic>=2,<3"
```

## Run the application

From the project directory, run:

```bash
python main.py
```

The program reads `employees.csv` from the current directory. Keep the input file alongside `main.py`, or run the command from the directory containing `employees.csv`.

## Input CSV format

The first row must contain these column headers:

```csv
employee_id,name,department,monthly_salary,days_worked,overtime_hours
EMP-1001,Arun,IT,44000,20,5
EMP-1002,Priya,HR,33000,22,10
```

Validation rules:

- Employee IDs must match `EMP-` followed by exactly four digits (for example, `EMP-1001`).
- Departments must be `IT` or `HR`.
- Monthly salary must be greater than zero.
- Days worked must be between 0 and 22.
- Overtime hours must be zero or greater.

Invalid rows are skipped for payroll calculations and recorded in `payroll_errors.log`.

## Payroll calculation

- Daily salary is monthly salary divided by 22.
- Attendance pay is daily salary multiplied by days worked.
- Overtime pay is overtime hours multiplied by 500.
- Final salary is attendance pay plus overtime pay.
- Payroll amounts are calculated with `Decimal` and rounded to two decimal places.

## Output

Running the program creates or overwrites:

- `payroll_report.csv` — valid payroll records, sorted by final salary from highest to lowest.
- `payroll_errors.log` — row numbers and validation errors for rejected records.

The terminal also displays the total payroll, department totals, number of processed and invalid records, and employee IDs with more than 20 overtime hours.
