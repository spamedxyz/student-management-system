
"""Business logic for the Student Management System."""

import asyncio
import time
from concurrent.futures import ThreadPoolExecutor
from typing import Any

IO_DELAY_SECONDS = 2

students: dict[int, dict[str, Any]] = {}
next_id = 1


def calculate_grade(mark: float) -> str:
    """Calculate a grade for a mark between 0 and 100."""
    if isinstance(mark, bool) or not isinstance(mark, (int, float)):
        raise ValueError("Mark must be a number.")

    if not 0 <= mark <= 100:
        raise ValueError("Mark must be between 0 and 100.")

    if mark >= 90:
        return "A"
    if mark >= 80:
        return "B"
    if mark >= 70:
        return "C"
    if mark >= 60:
        return "D"
    return "F"


def validate_student(
    name: str, mark: float, exclude_id: int | None = None
) -> None:
    """Validate student name, uniqueness, and mark."""
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Student name is required.")

    calculate_grade(mark)

    for student_id, student in students.items():
        if student_id != exclude_id and (
            student["name"].casefold() == name.strip().casefold()
        ):
            raise ValueError("Student name already exists.")


def get_all_students() -> list[dict[str, Any]]:
    """Return all student records."""
    return list(students.values())


def add_student(name: str, mark: float) -> dict[str, Any]:
    """Add a new student."""
    global next_id

    validate_student(name, mark)

    student = {
        "id": next_id,
        "name": name.strip(),
        "mark": mark,
        "grade": calculate_grade(mark),
    }

    students[next_id] = student
    next_id += 1
    return student


def update_student(
    student_id: int, name: str, mark: float
) -> dict[str, Any] | None:
    """Update an existing student."""
    if student_id not in students:
        return None

    validate_student(name, mark, exclude_id=student_id)

    student = {
        "id": student_id,
        "name": name.strip(),
        "mark": mark,
        "grade": calculate_grade(mark),
    }

    students[student_id] = student
    return student


def delete_student(student_id: int) -> bool:
    """Delete a student if the ID exists."""
    return students.pop(student_id, None) is not None


def run_job(job_name: str, snapshot: dict[str, Any]) -> str:
    """Simulate one independent I/O job."""
    time.sleep(IO_DELAY_SECONDS)
    return f"{job_name} completed for {snapshot['name']}"


def run_sequential(snapshot: dict[str, Any]) -> list[str]:
    """Run four jobs sequentially."""
    jobs = [
        "Save record",
        "Calculate grade",
        "Prepare report",
        "Send notification",
    ]
    return [run_job(job, snapshot) for job in jobs]


def run_threaded(snapshot: dict[str, Any]) -> list[str]:
    """Run four jobs using threads."""
    jobs = [
        "Save record",
        "Calculate grade",
        "Prepare report",
        "Send notification",
    ]

    with ThreadPoolExecutor(max_workers=4) as executor:
        return list(executor.map(
            lambda job: run_job(job, snapshot), jobs
        ))


async def async_job(
    job_name: str, snapshot: dict[str, Any]
) -> str:
    """Simulate one asynchronous I/O job."""
    await asyncio.sleep(IO_DELAY_SECONDS)
    return f"{job_name} completed for {snapshot['name']}"


async def run_async(snapshot: dict[str, Any]) -> list[str]:
    """Run four jobs concurrently using asyncio."""
    jobs = [
        "Save record",
        "Calculate grade",
        "Prepare report",
        "Send notification",
    ]

    return await asyncio.gather(
        *(async_job(job, snapshot) for job in jobs)
    )
