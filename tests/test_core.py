import pytest
from datetime import date
from src.core.diary.training_diary import TrainingDiary
from src.core.models.exercise import Exercise
from src.core.models.workout import Workout
from src.core.models.set import Set

# ==== Exercise Tests ====

def test_exercise_creation():
    ex = Exercise(1, "Жим лёжа")
    assert ex.id == 1
    assert ex.name == "Жим лёжа"
    assert ex.is_active

def test_exercise_rename():
    ex = Exercise(1, "Жим лёжа")
    ex.rename("Приседания")
    assert ex.name == "Приседания"

# ==== Set Tests ====

def test_set_creation():
    set = Set(1, 1, 100.0, 10)
    assert set.id == 1
    assert set.exercise_id == 1
    assert set.weight == 100.0
    assert set.reps == 10

def test_set_get_tonnage():
    set = Set(1, 1, 100.0, 10)
    assert set.get_tonnage() == 1000.0

# ==== Workout Tests ====

def test_workout_creation():
    workout = Workout(1, date.today(), "Test notes", [])
    assert workout.id == 1
    assert workout.date == date.today()
    assert workout.notes == "Test notes"
    assert workout.sets == []

def test_workout_add_set():
    workout = Workout(1, date.today(), "Test notes", [])
    workout.add_set(1, 100.0, 10)
    assert len(workout.sets) == 1
    assert workout.sets[0].exercise_id == 1
    assert workout.sets[0].weight == 100.0
    assert workout.sets[0].reps == 10

def test_workout_get_total_tonnage():
    workout = Workout(1, date.today(), "Test notes", [])
    workout.add_set(1, 100.0, 10)
    workout.add_set(2, 50.0, 5)
    assert workout.get_total_tonnage() == 1250.0

def test_workout_get_exercises_usage():
    workout = Workout(1, date.today(), "Test notes", [])
    workout.add_set(1, 100.0, 10)
    workout.add_set(2, 50.0, 5)
    assert workout.get_exercises_usage() == {1, 2}

def test_workout_get_next_id_set():
    workout = Workout(1, date.today(), "Test notes", [])
    assert workout._get_next_id_set([]) == 1
    workout.add_set(1, 100.0, 10)
    assert workout._get_next_id_set(workout.sets) == 2
    workout.add_set(2, 50.0, 5)
    assert workout._get_next_id_set(workout.sets) == 3

def test_workout_get_sets():
    workout = Workout(1, date.today(), "Test notes", [])
    workout.add_set(1, 100.0, 10)
    workout.add_set(2, 50.0, 5)
    sets_list = workout.get_sets()
    assert len(sets_list) == 2
    assert sets_list[0] == {"id": 1, "exercise_id": 1, "weight": 100.0, "reps": 10}
    assert sets_list[1] == {"id": 2, "exercise_id": 2, "weight": 50.0, "reps": 5}

def test_workout_delete_set():
    workout = Workout(1, date.today(), "Test notes", [])
    workout.add_set(1, 100.0, 10)
    workout.add_set(2, 50.0, 5)
    workout.delete_set(1)
    assert len(workout.sets) == 1
    assert workout.sets[0].id == 2

def test_workout_change_set():
    workout = Workout(1, date.today(), "Test notes", [])
    workout.add_set(1, 100.0, 10)
    workout.change_set(1, 2, 50.0, 5)
    assert len(workout.sets) == 1
    assert workout.sets[0].id == 1
    assert workout.sets[0].exercise_id == 2
    assert workout.sets[0].weight == 50.0
    assert workout.sets[0].reps == 5

def test_workout_delete_set_not_found():
    workout = Workout(1, date.today(), "Test notes", [])
    with pytest.raises(ValueError):
        workout.delete_set(1)

def test_workout_change_set_not_found():
    workout = Workout(1, date.today(), "Test notes", [])
    with pytest.raises(ValueError):
        workout.change_set(1, 2, 50.0, 5)

# === TrainingDiary Tests ====

def test_training_diary_creation():
    diary = TrainingDiary()
    assert diary.exercises == []
    assert diary.workouts == []

def test_training_diary_add_exercise():
    diary = TrainingDiary()
    diary.add_exercise("Жим лёжа")
    assert len(diary.exercises) == 1
    assert diary.exercises[0].id == 1
    assert diary.exercises[0].name == "Жим лёжа"

def test_training_diary_create_workout():
    diary = TrainingDiary()
    diary.create_workout(date.today(), "Test notes")
    assert len(diary.workouts) == 1
    assert diary.workouts[0].id == 1
    assert diary.workouts[0].date == date.today()
    assert diary.workouts[0].notes == "Test notes"

def test_training_diary_delete_workout():
    diary = TrainingDiary()
    diary.create_workout(date.today(), "Test notes")
    diary.delete_workout(1)
    assert len(diary.workouts) == 0

def test_training_diary_delete_workout_not_found():
    diary = TrainingDiary()
    with pytest.raises(ValueError):
        diary.delete_workout(1)

def test_training_diary_update_workout_notes():
    diary = TrainingDiary()
    diary.create_workout(date.today(), "Test notes")
    diary.update_workout_notes(1, "Updated notes")
    assert diary.workouts[0].notes == "Updated notes"

def test_training_diary_update_workout_notes_not_found():
    diary = TrainingDiary()
    with pytest.raises(ValueError):
        diary.update_workout_notes(1, "Updated notes")

def test_training_diary_add_set():
    diary = TrainingDiary()
    diary.add_exercise("Жим лёжа")
    diary.create_workout(date.today(), "Test notes")
    diary.add_set(1, 1, 100.0, 10)
    assert len(diary.workouts[0].sets) == 1
    assert diary.workouts[0].sets[0].exercise_id == 1
    assert diary.workouts[0].sets[0].weight == 100.0
    assert diary.workouts[0].sets[0].reps == 10

def test_training_diary_delete_exercise():
    diary = TrainingDiary()
    diary.add_exercise("Жим лёжа")
    diary.delete_exercise(1)
    assert not diary.exercises[0].is_active

def test_training_diary_get_active_exercises():
    diary = TrainingDiary()
    diary.add_exercise("Жим лёжа")
    diary.add_exercise("Приседания")
    diary.delete_exercise(1)
    active_exercises = diary.get_active_exercises()
    assert len(active_exercises) == 1
    assert next(iter(active_exercises)).name == "Приседания"

def test_training_diary_get_last_set_for_exercise():
    diary = TrainingDiary()
    diary.add_exercise("Жим лёжа")
    diary.create_workout(date(2026, 6, 1), "Workout 1")
    diary.add_set(1, 1, 100.0, 10)
    diary.create_workout(date(2026, 6, 2), "Workout 2")
    diary.add_set(2, 1, 110.0, 8)
    
    last_set = diary.get_last_set_for_exercise(1)
    assert last_set.weight == 110.0
    assert last_set.reps == 8
    
def test_training_diary_get_last_set_for_exercise_not_found():
    diary = TrainingDiary()
    diary.add_exercise("Жим лёжа")
    with pytest.raises(ValueError):
        diary.get_last_set_for_exercise(1)

def test_training_diary_rename_exercise():
    diary = TrainingDiary()
    diary.add_exercise("Жим лёжа")
    diary.rename_exercise(1, "Приседания")
    assert diary.exercises[0].name == "Приседания"

def test_training_diary_rename_exercise_not_found():
    diary = TrainingDiary()
    with pytest.raises(ValueError):
        diary.rename_exercise(1, "Приседания")

def test_training_diary_delete_exercise_not_found():
    diary = TrainingDiary()
    with pytest.raises(ValueError):
        diary.delete_exercise(1)

def test_training_diary_add_set_not_found():
    diary = TrainingDiary()
    with pytest.raises(ValueError):
        diary.add_set(1, 1, 100.0, 10)

def test_training_diary_change_set_not_found():
    diary = TrainingDiary()
    with pytest.raises(ValueError):
        diary.change_set(1, 1, 2, 50.0, 5)

def test_training_diary_delete_set_not_found():
    diary = TrainingDiary()
    with pytest.raises(ValueError):
        diary.delete_set(1, 1)

def test_training_diary_load_from_csv(monkeypatch):
    def mock_load_exercises():
        return [{"id": 1, "name": "Жим лёжа", "is_active": True}]
    
    def mock_load_workouts():
        return [{"id": 1, "date": date(2026, 6, 1), "notes": "Workout 1"}]
    
    def mock_load_sets():
        return [{"id": 1, "workout_id": 1, "exercise_id": 1, "weight": 100.0, "reps": 10}]
    
    monkeypatch.setattr("src.core.diary.training_diary.storage.load_exercises", mock_load_exercises)
    monkeypatch.setattr("src.core.diary.training_diary.storage.load_workouts", mock_load_workouts)
    monkeypatch.setattr("src.core.diary.training_diary.storage.load_sets", mock_load_sets)

    diary = TrainingDiary()
    diary.load_from_csv()

    assert len(diary.exercises) == 1
    assert diary.exercises[0].name == "Жим лёжа"
    
    assert len(diary.workouts) == 1
    assert diary.workouts[0].notes == "Workout 1"
    
    assert len(diary.workouts[0].sets) == 1
    assert diary.workouts[0].sets[0].weight == 100.0

def test_training_diary_save_to_csv(monkeypatch):
    saved_exercises = []
    saved_workouts = []
    saved_sets = []

    def mock_save_exercises(exercises):
        nonlocal saved_exercises
        saved_exercises = exercises

    def mock_save_workouts(workouts):
        nonlocal saved_workouts
        saved_workouts = workouts

    def mock_save_sets(sets):
        nonlocal saved_sets
        saved_sets = sets

    monkeypatch.setattr("src.core.diary.training_diary.storage.save_exercises", mock_save_exercises)
    monkeypatch.setattr("src.core.diary.training_diary.storage.save_workouts", mock_save_workouts)
    monkeypatch.setattr("src.core.diary.training_diary.storage.save_sets", mock_save_sets)

    diary = TrainingDiary()
    diary.add_exercise("Жим лёжа")
    diary.create_workout(date(2026, 6, 1), "Workout 1")
    diary.add_set(1, 1, 100.0, 10)
    
    diary.save_to_csv()

    assert len(saved_exercises) == 1
    assert saved_exercises[0]["name"] == "Жим лёжа"
    
    assert len(saved_workouts) == 1
    assert saved_workouts[0]["notes"] == "Workout 1"
    
    assert len(saved_sets) == 1
    assert saved_sets[0]["weight"] == 100.0