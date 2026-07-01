from datetime import date

from .set import Set


class Workout:
    def __init__(self, id: int, date: date, notes: str, sets: list[Set]):
        self.id = id
        self.date = date
        self.notes = notes
        self.sets = sets

    def _get_next_id_set(self, items: list) -> int:
        if not items:
            return 1
        return max(item.id for item in items) + 1

    def add_set(self, exercise_id: int, weight: float, reps: int) -> None:
        id = self._get_next_id_set(self.sets)
        self.sets.append(Set(id, exercise_id, weight, reps))

    def delete_set(self, set_id: int) -> None:
        for workout_set in self.sets:
            if workout_set.id == set_id:
                self.sets.remove(workout_set)
                return
        raise ValueError(f"Set with id {set_id} not found in this workout")

    def change_set(
        self, set_id: int, new_exercise_id: int, new_weight: float, new_reps: int
    ) -> None:
        for workout_set in self.sets:
            if workout_set.id == set_id:
                self.sets.remove(workout_set)
                self.sets.append(Set(set_id, new_exercise_id, new_weight, new_reps))
                return
        raise ValueError(f"Set with id {set_id} not found in this workout")

    def get_total_tonnage(self) -> float:
        total_tonnage = 0.0
        for set_of_workout in self.sets:
            total_tonnage += set_of_workout.get_tonnage()
        return total_tonnage

    def get_exercises_usage(self) -> set[int]:
        usage_exercises = set()
        for set_of_workout in self.sets:
            usage_exercises.add(set_of_workout.exercise_id)
        return usage_exercises

    def get_sets(self) -> list[dict]:
        sets = []
        for workout_set in self.sets:
            sets.append(
                {
                    "id": workout_set.id,
                    "exercise_id": workout_set.exercise_id,
                    "weight": workout_set.weight,
                    "reps": workout_set.reps,
                }
            )
        return sets
