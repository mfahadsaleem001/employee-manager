from dataclasses import dataclass


@dataclass
class Employee:
    full_name: str
    email: str
    department: str
    position: str
    salary: float
    joining_date: str