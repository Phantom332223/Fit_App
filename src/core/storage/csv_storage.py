import csv
from pathlib import Path
from datetime import datetime, date

_BASE_DIR = Path(__file__).parent.parent.parent

EXERCISES_PATH = _BASE_DIR / "data" / "exercises.csv"
WORKOUTS_PATH = _BASE_DIR / "data" / "workouts.csv"
SETS_PATH = _BASE_DIR / "data" / "sets.csv"

def load_exercises() -> list[dict]:
    rows = _load_csv(EXERCISES_PATH, ["id", "name", "is_active"])
    result = []
    for row in rows:
        if not _validate_row(row, ["id", "name"]):
            continue
        result.append({
            "id": _parse_int(row.get("id", 0)),
            "name": row.get("name", ""),
            "is_active": _parse_bool(row.get("is_active", "1"))
        })
    return result

def load_workouts() -> list[dict]:
    rows = _load_csv(WORKOUTS_PATH, ["id", "date", "notes"])
    result = []
    for row in rows:
        if not _validate_row(row, ["id", "date"]):
            continue
        result.append({
            "id": _parse_int(row.get("id", 0)),
            "date": _parse_date(row.get("date", "")),
            "notes": row.get("notes", "")
        })
    return result

def load_sets() -> list[dict]:
    rows = _load_csv(SETS_PATH, ["id", "workout_id", "exercise_id", "weight", "reps"])
    result = []
    for row in rows:
        if not _validate_row(row, ["id", "workout_id", "exercise_id"]):
            continue
        result.append({
            "id": _parse_int(row.get("id", 0)),
            "workout_id": _parse_int(row.get("workout_id", 0)),
            "exercise_id": _parse_int(row.get("exercise_id", 0)),
            "weight": _parse_float(row.get("weight", 0.0)),
            "reps": _parse_int(row.get("reps", 0))
        })
    return result

def _load_csv(file_path: Path, fieldnames: list[str]) -> list[dict]:
    try:
        _ensure_csv(file_path,fieldnames)
        return _read_csv(file_path)

    except Exception as e:
        print(f"Unknown error while load csv file: {e}")
        return []
    
def _ensure_csv(file_path: Path, fieldnames: list[str]) -> None:
    """Creates a folder with CSV files if it doesn't exist"""
    if not file_path.exists():
        file_path.parent.mkdir(parents=True, exist_ok=True)
        with open(file_path, 'w', newline='', encoding='utf-8') as f:
            csv.DictWriter(f, fieldnames=fieldnames).writeheader()

def _read_csv(file_path: Path) -> list[dict]:
    """read CSV file, without empty strings."""
    with open(file_path, 'r', newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        result = []
        for row in reader:
            if any(value for value in row.values()):
                result.append(row)
        return result


def save_workouts(workouts: list[dict]) -> None:
    rows = []
    for workout in workouts:
        row = workout.copy()
        row["date"] = row["date"].strftime("%Y-%m-%d")
        rows.append(row)
    _write_csv(WORKOUTS_PATH, rows, ["id", "date", "notes"])

def save_sets(sets_list: list[dict]) -> None:
    _write_csv(SETS_PATH, sets_list, ["id", "workout_id", "exercise_id", "weight", "reps"])

def save_exercises(exercises: list[dict]) -> None:
    _write_csv(EXERCISES_PATH, exercises, ["id", "name", "is_active"])

def _write_csv(file_path: Path, data: list[dict], fieldnames: list[str]) -> None:
    try:
        _ensure_csv(file_path,fieldnames)
        with open(file_path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(data)

    except Exception as e:
        print(f"Unknown error while write the csv file: {e}")

def _append_csv(file_path: Path, rows: list[dict], fieldnames: list[str]) -> None:
    try:
        _ensure_csv(file_path,fieldnames)
        with open(file_path, 'a', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writerows(rows)

    except Exception as e:
        print(f"Unknown error while append to csv file: {e}")

def clear_csv(file_path: Path, fieldnames: list[str]) -> None:
    try:
        with open(file_path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
    except Exception as e:
        print(f"Unknown error while clearing csv file: {e}")

def _validate_row(row: dict, required_keys: list[str]) -> bool:
    if not row:
        return False
    return all(key in row for key in required_keys)

def _parse_date(date_str: str) -> date:
    if not date_str:
        return None
    
    formats = ["%Y-%m-%d", "%d.%m.%Y", "%d-%m-%Y"]
    for fmt in formats:
        try:
            return datetime.strptime(date_str, fmt).date()
        except ValueError:
            continue
    
    print(f"Warning: Unknown date format '{date_str}'")

def _parse_int(value: str) -> int:
    try:
        return int(value)
    except (ValueError, TypeError):
        return 0

def _parse_float(value: str) -> float:
    try:
        return float(value)
    except (ValueError, TypeError):
        return 0.0

def _parse_bool(value: str) -> bool:
    if isinstance(value, bool):
        return value
    if value is None:
        return False
    text = str(value).strip().lower()
    if text in ("1", "true", "yes"):
        return True
    if text in ("0", "false", "no", ""):
        return False
    try:
        return bool(int(text))
    except (ValueError, TypeError):
        return False