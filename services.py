
from constants import MIN_MARK, MAX_MARK, MIN_NAME_LENGTH

STUDENTS = []
NEXT_STUDENT_ID = 1


def get_all_students() -> list:
    """Return all student records."""
    return STUDENTS


def create_student(name: str, mark: float) -> dict:
    """Create and store a new student record."""
    global NEXT_STUDENT_ID

    if not isinstance(name, str) or len(name.strip()) < MIN_NAME_LENGTH:
        raise ValueError("Invalid student name")

    if isinstance(mark, bool) or not isinstance(mark, (int, float)):
        raise ValueError("Mark must be a number")

    if not MIN_MARK <= mark <= MAX_MARK:
        raise ValueError("Mark must be between 0 and 100")

    student = {
        "id": NEXT_STUDENT_ID,
        "name": name.strip(),
        "mark": mark
    }

    STUDENTS.append(student)
    NEXT_STUDENT_ID += 1

    return student


def get_student_by_id(student_id: int) -> dict | None:
    """Find a student using their ID."""
    for student in STUDENTS:
        if student["id"] == student_id:
            return student
    return None


def update_student(student_id: int, name: str, mark: float) -> dict | None:
    """Update an existing student record."""
    if not isinstance(name, str) or len(name.strip()) < MIN_NAME_LENGTH:
        raise ValueError("Invalid student name")

    if isinstance(mark, bool) or not isinstance(mark, (int, float)):
        raise ValueError("Mark must be a number")

    if not MIN_MARK <= mark <= MAX_MARK:
        raise ValueError("Mark must be between 0 and 100")

    student = get_student_by_id(student_id)

    if student is None:
        return None

    student["name"] = name.strip()
    student["mark"] = mark

    return student


def delete_student(student_id: int) -> bool:
    """Delete a student using their ID."""
    student = get_student_by_id(student_id)

    if student is None:
        return False

    STUDENTS.remove(student)
    return True


def calculate_grade(mark: float) -> str:
    """Calculate student grade based on marks."""

    if isinstance(mark, bool) or not isinstance(mark, (int, float)):
        raise ValueError("Mark must be a number")

    if not MIN_MARK <= mark <= MAX_MARK:
        raise ValueError("Mark must be between 0 and 100")

    if mark >= 80:
        return "A"
    elif mark >= 70:
        return "B"
    elif mark >= 60:
        return "C"
    elif mark >= 50:
        return "D"
    else:
        return "F"

    
import time
import asyncio
from concurrent.futures import ThreadPoolExecutor


SAMPLE_STUDENT = {
    "id": 1,
    "name": "Ali",
    "mark": 85
}


def save_sample_record():
    time.sleep(2)
    return f"Student record saved: {SAMPLE_STUDENT}"


def calculate_sample_grade():
    time.sleep(2)
    grade = calculate_grade(SAMPLE_STUDENT["mark"])
    return f"Student grade calculated: {grade}"


def prepare_sample_report():
    time.sleep(2)
    return f"Student report prepared for: {SAMPLE_STUDENT['name']}"


def send_sample_notification():
    time.sleep(2)
    return f"Notification prepared for: {SAMPLE_STUDENT['name']}"


def run_sequential():
    start_time = time.perf_counter()

    results = [
        save_sample_record(),
        calculate_sample_grade(),
        prepare_sample_report(),
        send_sample_notification()
    ]

    elapsed_time = time.perf_counter() - start_time
    return results, elapsed_time


def run_threaded():
    start_time = time.perf_counter()

    with ThreadPoolExecutor(max_workers=4) as executor:
        futures = [
            executor.submit(save_sample_record),
            executor.submit(calculate_sample_grade),
            executor.submit(prepare_sample_report),
            executor.submit(send_sample_notification)
        ]

        results = [future.result() for future in futures]

    elapsed_time = time.perf_counter() - start_time
    return results, elapsed_time


async def async_save_sample_record():
    await asyncio.sleep(2)
    return f"Student record saved: {SAMPLE_STUDENT}"


async def async_calculate_sample_grade():
    await asyncio.sleep(2)
    grade = calculate_grade(SAMPLE_STUDENT["mark"])
    return f"Student grade calculated: {grade}"


async def async_prepare_sample_report():
    await asyncio.sleep(2)
    return f"Student report prepared for: {SAMPLE_STUDENT['name']}"


async def async_send_sample_notification():
    await asyncio.sleep(2)
    return f"Notification prepared for: {SAMPLE_STUDENT['name']}"


async def run_asyncio():
    start_time = time.perf_counter()

    results = await asyncio.gather(
        async_save_sample_record(),
        async_calculate_sample_grade(),
        async_prepare_sample_report(),
        async_send_sample_notification()
    )

    elapsed_time = time.perf_counter() - start_time
    return results, elapsed_time

