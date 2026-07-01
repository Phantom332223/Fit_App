from datetime import date

from src.core.diary.training_diary import TrainingDiary


class AppAPI:
    def __init__(self, training_diary: TrainingDiary):
        self.training_diary = training_diary

    def add_exercise(self, name: str) -> None:
        self.training_diary.add_exercise(name)

    def rename_exercise(self, exercise_id: int, new_name: str) -> None:
        self.training_diary.rename_exercise(exercise_id, new_name)

    def delete_exercise(self, exercise_id: int) -> None:
        self.training_diary.delete_exercise(exercise_id)

    def add_set(
        self, workout_id: int, exercise_id: int, weight: float, reps: int
    ) -> None:
        self.training_diary.add_set(workout_id, exercise_id, weight, reps)

    def delete_set(self, workout_id: int, set_id: int) -> None:
        self.training_diary.delete_set(workout_id, set_id)

    def change_set(
        self,
        workout_id: int,
        set_id: int,
        new_exercise_id: int,
        new_weight: float,
        new_reps: int,
    ) -> None:
        self.training_diary.change_set(
            workout_id, set_id, new_exercise_id, new_weight, new_reps
        )

    def list_exercises(self) -> list[dict]:
        exercises = []
        for exercise in self.training_diary.get_active_exercises():
            exercises.append({"id": exercise.id, "name": exercise.name})
        return exercises

    def list_workouts(self) -> list[dict]:
        workouts = []
        for workout in self.training_diary.workouts:
            workouts.append(
                {
                    "id": workout.id,
                    "date": workout.date,
                    "notes": workout.notes,
                    "sets": workout.get_sets(),
                }
            )
        return workouts

    def create_workout(self, date: date, notes: str = "") -> int:
        workout = self.training_diary.create_workout(date, notes)
        return workout.id

    def delete_workout(self, workout_id: int) -> None:
        self.training_diary.delete_workout(workout_id)

    def update_workout_notes(self, workout_id: int, new_notes: str) -> None:
        self.training_diary.update_workout_notes(workout_id, new_notes)

    def get_workout(self, workout_id: int) -> dict:
        for workout in self.training_diary.workouts:
            if workout.id == workout_id:
                sets_data = []
                for set_obj in workout.sets:
                    sets_data.append(
                        {
                            "id": set_obj.id,
                            "exercise_id": set_obj.exercise_id,
                            "weight": set_obj.weight,
                            "reps": set_obj.reps,
                        }
                    )
                return {
                    "id": workout.id,
                    "date": workout.date,
                    "notes": workout.notes,
                    "sets": sets_data,
                }

        raise ValueError(f"Workout with id {workout_id} not found")

    def get_workout_sets_with_names(self, workout_id: int) -> list[dict]:
        exercise_names = {ex.id: ex.name for ex in self.training_diary.exercises}

        workout = self.get_workout(workout_id)
        sets = []
        for set_data in workout["sets"]:
            exercise_name = exercise_names.get(set_data["exercise_id"], "Unknown")
            sets.append(
                {
                    "id": set_data["id"],
                    "exercise_name": exercise_name,
                    "weight": set_data["weight"],
                    "reps": set_data["reps"],
                }
            )
        return sets

    def load_data(self) -> None:
        self.training_diary.load_from_csv()

    def save_data(self) -> None:
        self.training_diary.save_to_csv()
