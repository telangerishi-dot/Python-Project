# AGENTS.md

## 1. Project Overview

This project is an Employee Payroll System developed using Python.

The application manages employee information, attendance records, and salary calculations.

It calculates employee salaries based on attendance, overtime hours, and applicable salary rules.

The system validates input data and generates payroll reports.

## 2. Technology Stack

- Python
- CSV module
- JSON module
- Regular Expressions (re)
- Decimal
- Enum
- Pydantic
- functools (map, reduce, wraps)

Do not introduce additional libraries unless explicitly required.

## 3. Project Requirements

Follow the original assignment requirements strictly.

### Employee Model

- Use Pydantic BaseModel for employee data validation.
- Employee ID must follow the format EMP- followed by exactly 4 digits.
- Department must use an Enum.
- Allowed departments:
  - IT
  - HR

### Attendance Model

- Use Pydantic for attendance validation.
- Days worked must be between 0 and 31.
- Overtime hours must be a Decimal value greater than or equal to zero.

### Payroll Calculation

- Calculate employee salary using the existing salary calculation logic.
- Use Decimal for financial calculations.
- Handle overtime calculations correctly.
- Generate payroll results using the existing project structure.

## 4. Mandatory Python Concepts

The following concepts must be used as required by the assignment:

1. map()
2. filter()
3. lambda
4. reduce()

Do not remove these concepts or replace them with unnecessary alternative implementations.

## 5. Code Guidelines

- Write simple and readable Python code.
- Follow basic PEP 8 coding standards.
- Use meaningful variable and function names.
- Keep the code suitable for a junior-level Python developer.
- Avoid unnecessary classes and functions.
- Avoid overengineering.
- Do not add unnecessary comments.
- Maintain the existing coding style.

## 6. File Handling

- Use CSV for reading employee and attendance records.
- Use the existing output file structure.
- Handle missing files and invalid records appropriately.
- Do not change existing file names without permission.

## 7. Validation and Error Handling

- Use Pydantic validation for input data.
- Handle invalid employee IDs.
- Handle invalid department values.
- Handle invalid attendance records.
- Do not silently ignore unexpected errors.

## 8. Important Instructions for AI Agents

Before modifying the project:

1. Read and understand the existing code.
2. Understand the complete execution flow.
3. Check the original assignment requirements.
4. Identify the exact changes requested.

While modifying the project:

1. Do not rewrite the complete project unnecessarily.
2. Do not remove mandatory Python concepts.
3. Do not introduce unnecessary dependencies.
4. Do not change existing business logic without permission.
5. Preserve the original project structure.

After modifying the project:

1. Check Python syntax.
2. Run the application.
3. Verify salary calculations.
4. Verify input validation.
5. Check generated output files.
6. Report any errors clearly.

## 9. Final Rule

The original assignment requirements have the highest priority.

Do not add unnecessary features or make the project more complex than required.

Always prefer simple, correct, readable, and maintainable code.