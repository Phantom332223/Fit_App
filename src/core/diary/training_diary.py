from datetime import date

from src.core import storage

from ..models.exercise import Exercise
from ..models.set import Set
from ..models.workout import Workout


class ExerciseAlreadyExistsError(Exception):
    pass


class TrainingDiary:
    def __init__(self):
        self.workouts = []
        self.exercises = []

    def create_workout(self, date: date, notes: str = "") -> Workout:
        workout_id = self._get_next_id(self.workouts)
        workout = Workout(workout_id, date, notes, [])
        self.workouts.append(workout)
        return workout

    def delete_workout(self, workout_id: int) -> None:
        removable_workout = self._find_workout(workout_id)
        self.workouts.remove(removable_workout)

    def update_workout_notes(self, workout_id: int, new_notes: str) -> None:
        self._find_workout(workout_id).notes = new_notes

    def add_exercise(self, name: str) -> None:
        for ex in self.exercises:
            if ex.name.lower() == name.lower():
                if not ex.is_active:
                    ex.is_active = True
                else:
                    raise ExerciseAlreadyExistsError(
                        f"Exercise '{name}' already exists"
                    )
                return
        exercise_id = self._get_next_id(self.exercises)
        self.exercises.append(Exercise(exercise_id, name))

    def rename_exercise(self, exercise_id: int, new_name: str) -> None:
        for exercise in self.exercises:
            if exercise.id == exercise_id:
                exercise.name = new_name
                return
        raise ValueError(f"Exercise with id {exercise_id} not found")

    def delete_exercise(self, exercise_id: int) -> None:
        for exercise in self.exercises:
            if exercise.id == exercise_id:
                exercise.is_active = False
                return
        raise ValueError(f"Exercise with id {exercise_id} not found")

    def get_active_exercises(self) -> list[Exercise]:
        return [ex for ex in self.exercises if ex.is_active]

    def add_set(
        self, workout_id: int, exercise_id: int, weight: float, reps: int
    ) -> None:
        self._find_workout(workout_id).add_set(exercise_id, weight, reps)

    def delete_set(self, workout_id: int, set_id: int) -> None:
        self._find_workout(workout_id).delete_set(set_id)

    def change_set(
        self,
        workout_id: int,
        set_id: int,
        new_exercise_id: int,
        new_weight: float,
        new_reps: int,
    ) -> None:
        self._find_workout(workout_id).change_set(
            set_id, new_exercise_id, new_weight, new_reps
        )

    def get_last_set_for_exercise(self, exercise_id: int) -> Set:
        current_set = None
        current_date = None
        for workout in self.workouts:
            for workout_set in workout.sets:
                if exercise_id == workout_set.exercise_id:
                    if current_set is None or current_date < workout.date:
                        current_set = workout_set
                        current_date = workout.date

        if current_set is None:
            raise ValueError(f"Set with exercise_id {exercise_id} not found")

        return current_set

    def load_from_csv(self) -> None:
        exercises = storage.load_exercises()
        for exercise in exercises:
            self.exercises.append(
                Exercise(exercise["id"], exercise["name"], exercise["is_active"])
            )

        workouts = storage.load_workouts()
        for workout in workouts:
            self.workouts.append(
                Workout(workout["id"], workout["date"], workout["notes"], [])
            )

        set_rows = storage.load_sets()
        for set_row in set_rows:
            for workout in self.workouts:
                if set_row["workout_id"] == workout.id:
                    workout.sets.append(
                        Set(set_row["id"], set_row["exercise_id"], set_row["weight"], set_row["reps"])
                    )

    def save_to_csv(self) -> None:
        exercises = []
        sets = []
        workouts = []

        for exercise in self.exercises:
            exercises.append(
                {
                    "id": exercise.id,
                    "name": exercise.name,
                    "is_active": exercise.is_active,
                }
            )
        for workout in self.workouts:
            workouts.append(
                {"id": workout.id, "date": workout.date, "notes": workout.notes}
            )
            for workout_set in workout.sets:
                sets.append(
                    {
                        "id": workout_set.id,
                        "workout_id": workout.id,
                        "exercise_id": workout_set.exercise_id,
                        "weight": workout_set.weight,
                        "reps": workout_set.reps,
                    }
                )

        storage.save_exercises(exercises)
        storage.save_workouts(workouts)
        storage.save_sets(sets)

    def _get_next_id(self, items: list) -> int:
        if not items:
            return 1
        return max(item.id for item in items) + 1

    def _find_workout(self, workout_id) -> Workout:
        for workout in self.workouts:
            if workout.id == workout_id:
                return workout
        raise ValueError(f"Workout with id {workout_id} not found")
