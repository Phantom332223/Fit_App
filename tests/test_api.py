import pytest
from datetime import date
from src.core.diary.training_diary import TrainingDiary
from src.api import AppAPI

@pytest.fixture
def api():
    diary = TrainingDiary()
    return AppAPI(diary)

def test_api_add_exercise(api):
    api.add_exercise("Жим лёжа")
    exercises = api.list_exercises()
    assert len(exercises) == 1
    assert exercises[0]["name"] == "Жим лёжа"

def test_api_rename_exercise(api): 
    api.add_exercise("Жим лёжа")
    api.rename_exercise(1, "Приседания")
    exercises = api.list_exercises()
    assert exercises[0]["name"] == "Приседания"

def test_api_rename_exercise_not_found(api):
    with pytest.raises(ValueError):
        api.rename_exercise(1, "Приседания")

def test_api_delete_exercise(api):
    api.add_exercise("Жим лёжа")
    api.delete_exercise(1)
    exercises = api.list_exercises()
    assert len(exercises) == 0

def test_api_delete_exercise_not_found(api):
    with pytest.raises(ValueError):
        api.delete_exercise(1)

def test_api_create_workout(api):
    workout_id = api.create_workout(date.today(), "Test notes")
    workouts = api.list_workouts()
    assert len(workouts) == 1
    assert workouts[0]["id"] == workout_id
    assert workouts[0]["notes"] == "Test notes"

def test_api_delete_workout(api):
    workout_id = api.create_workout(date.today(), "Test notes")
    api.delete_workout(workout_id)
    assert len(api.list_workouts()) == 0

def test_api_delete_workout_not_found(api):
    with pytest.raises(ValueError):
        api.delete_workout(1)

def test_api_update_workout_notes(api):
    workout_id = api.create_workout(date.today(), "Test notes")
    api.update_workout_notes(workout_id, "Updated notes")
    workouts = api.list_workouts()
    assert workouts[0]["notes"] == "Updated notes"

def test_api_update_workout_notes_not_found(api):
    with pytest.raises(ValueError):
        api.update_workout_notes(1, "Updated notes")

def test_api_add_set(api):
    api.create_workout(date.today(), "Test notes")
    api.add_set(1, 1, 100.0, 10)
    sets_list = api.training_diary.workouts[0].get_sets()
    assert len(sets_list) == 1
    assert sets_list[0] == {"id": 1, "exercise_id": 1, "weight": 100.0, "reps": 10}

def test_api_delete_set(api):
    api.create_workout(date.today(), "Test notes")
    api.add_set(1, 1, 100.0, 10)
    api.delete_set(1, 1)
    assert len(api.training_diary.workouts[0].sets) == 0

def test_api_change_set(api):
    api.create_workout(date.today(), "Test notes")
    api.add_set(1, 1, 100.0, 10)
    api.change_set(1, 1, 2, 50.0, 5)
    assert len(api.training_diary.workouts[0].sets) == 1
    assert api.training_diary.workouts[0].sets[0].exercise_id == 2
    assert api.training_diary.workouts[0].sets[0].weight == 50.0
    assert api.training_diary.workouts[0].sets[0].reps == 5

def test_api_delete_set_not_found(api):
    api.create_workout(date.today(), "Test notes")
    with pytest.raises(ValueError):
        api.delete_set(1, 1)

def test_api_change_set_not_found(api):
    api.create_workout(date.today(), "Test notes")
    with pytest.raises(ValueError):
        api.change_set(1, 1, 2, 50.0, 5)

def test_api_list_exercises(api):
    api.add_exercise("Жим лёжа")
    api.add_exercise("Приседания")
    exercises = api.list_exercises()
    assert len(exercises) == 2
    assert exercises[0]["name"] == "Жим лёжа"
    assert exercises[1]["name"] == "Приседания"
    
def test_api_list_workouts(api):
    api.create_workout(date.today(), "Test notes")
    workouts = api.list_workouts()
    assert len(workouts) == 1
    assert workouts[0]["notes"] == "Test notes"

def test_api_get_workout(api):
    api.create_workout(date.today(), "Test notes")
    api.add_set(1, 1, 100.0, 10)
    workout = api.get_workout(1)
    assert workout["id"] == 1
    assert workout["notes"] == "Test notes"
    assert len(workout["sets"]) == 1
    assert workout["sets"][0] == {"id": 1, "exercise_id": 1, "weight": 100.0, "reps": 10}

def test_api_get_workout_not_found(api):
    with pytest.raises(ValueError):
        api.get_workout(1)

def test_api_get_workout_sets_with_names(api):
    api.add_exercise("Жим лёжа")
    api.add_exercise("Приседания")
    api.create_workout(date.today(), "Test notes")
    api.add_set(1, 1, 100.0, 10)
    api.add_set(1, 2, 50.0, 5)
    sets = api.get_workout_sets_with_names(1)
    assert len(sets) == 2
    assert sets[0] == {"id": 1, "exercise_name": "Жим лёжа", "weight": 100.0, "reps": 10}
    assert sets[1] == {"id": 2, "exercise_name": "Приседания", "weight": 50.0, "reps": 5}