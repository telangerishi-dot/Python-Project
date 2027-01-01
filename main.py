import csv
import json
import re
import time

from decimal import Decimal
from enum import Enum
from functools import wraps, reduce

from pydantic import BaseModel, Field, ValidationError, field_validator


class Department(str, Enum):
    IT = "IT"
    HR = "HR"


class InvalidAttendanceError(Exception):
    pass


class Employee(BaseModel):
    employee_id: str
    name: str
    department: Department
    monthly_salary: Decimal = Field(gt=0)

    @field_validator("employee_id")
    @classmethod
    def validate_employee_id(cls, value):
        if not re.fullmatch(r"EMP-[0-9]{4}", value):
            raise ValueError("Invalid Employee ID")
        return value


class Attendance(BaseModel):
    employee_id: str
    days_worked: int = Field(ge=0, le=31)
    overtime_hours: Decimal = Field(ge=0)


class Payroll(BaseModel):
    employee_id: str
    name: str
    department: Department
    days_worked: int
    overtime_hours: Decimal
    attendance_pay: Decimal
    overtime_pay: Decimal
    final_salary: Decimal


class CSVFileManager:
    def __init__(self, file_name, mode):
        self.file_name = file_name
        self.mode = mode

    def __enter__(self):
        self.file = open(
            self.file_name,
            self.mode,
            newline="",
            encoding="utf-8",
        )
        return self.file

    def __exit__(self, exc_type, exc_value, traceback):
        self.file.close()
        return False


def log_execution(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.perf_counter()

        try:
            result = func(*args, **kwargs)
            print(
                f"{func.__name__} completed in "
                f"{time.perf_counter() - start_time:.4f} seconds"
            )
            return result
        except Exception as error:
            print(f"{func.__name__} failed: {error}")
            raise

    return wrapper


def read_employees(file_name):
    with CSVFileManager(file_name, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            yield row


def validate_record(row):
    try:
        employee = Employee(
            employee_id=row["employee_id"],
            name=row["name"],
            department=row["department"],
            monthly_salary=row["monthly_salary"],
        )

        attendance = Attendance(
            employee_id=row["employee_id"],
            days_worked=row["days_worked"],
            overtime_hours=row["overtime_hours"],
        )

        if attendance.days_worked > 22:
            raise InvalidAttendanceError(
                f"{employee.employee_id}: days worked cannot exceed 22"
            )

        return employee, attendance
    except ValidationError as error:
        raise ValueError(str(error))


@log_execution
def calculate_payroll(record):
    employee, attendance = record

    daily_salary = employee.monthly_salary / Decimal("22")
    attendance_pay = daily_salary * attendance.days_worked
    overtime_pay = attendance.overtime_hours * Decimal("500")
    final_salary = attendance_pay + overtime_pay

    return Payroll(
        employee_id=employee.employee_id,
        name=employee.name,
        department=employee.department,
        days_worked=attendance.days_worked,
        overtime_hours=attendance.overtime_hours,
        attendance_pay=attendance_pay.quantize(Decimal("0.01")),
        overtime_pay=overtime_pay.quantize(Decimal("0.01")),
        final_salary=final_salary.quantize(Decimal("0.01")),
    )


def write_payroll_report(file_name, payroll_records):
    columns = [
        "employee_id",
        "name",
        "department",
        "days_worked",
        "overtime_hours",
        "attendance_pay",
        "overtime_pay",
        "final_salary",
    ]

    with CSVFileManager(file_name, "w") as file:
        writer = csv.DictWriter(file, fieldnames=columns)
        writer.writeheader()

        for payroll in payroll_records:
            row = payroll.model_dump(mode="json")
            writer.writerow(row)


def write_errors(file_name, errors):
    with CSVFileManager(file_name, "w") as file:
        for error in errors:
            file.write(error + "\n")


def department_summary(payroll_records):
    return reduce(
        lambda totals, payroll: {
            **totals,
            payroll.department.value: totals.get(
                payroll.department.value,
                Decimal("0"),
            )
            + payroll.final_salary,
        },
        payroll_records,
        {},
    )


def main():
    valid_records = []
    invalid_records = []

    print("Reading employee attendance records...")

    try:
        rows = read_employees("employees.csv")

        for row_number, row in enumerate(rows, start=2):
            try:
                valid_records.append(validate_record(row))
            except (
                ValueError,
                InvalidAttendanceError,
                KeyError,
            ) as error:
                invalid_records.append(f"Row {row_number}: {error}")
    except FileNotFoundError:
        print("Error: employees.csv was not found.")
        return

    payroll_records = list(map(calculate_payroll, valid_records))

    payroll_records.sort(
        key=lambda payroll: payroll.final_salary,
        reverse=True,
    )

    high_overtime_employees = list(
        map(
            lambda payroll: payroll.employee_id,
            filter(
                lambda payroll: payroll.overtime_hours > 20,
                payroll_records,
            ),
        )
    )

    write_payroll_report("payroll_report.csv", payroll_records)
    write_errors("payroll_errors.log", invalid_records)

    totals = department_summary(payroll_records)
    total_payroll = sum(
        (payroll.final_salary for payroll in payroll_records),
        Decimal("0"),
    )

    summary = {
        "employees_processed": len(payroll_records),
        "total_payroll": float(total_payroll),
        "department_summary": {
            department: float(amount)
            for department, amount in totals.items()
        },
        "high_overtime_employees": high_overtime_employees,
        "invalid_records": len(invalid_records),
    }

    print("\nPayroll Summary:")
    print(json.dumps(summary, indent=4))


if __name__ == "__main__":
    main()      