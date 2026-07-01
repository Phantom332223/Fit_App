

class Set:
    
    def __init__(self, id: int, exercise_id: int, weight: float, reps: int):
        self.id = id
        self.exercise_id = exercise_id
        self.weight = weight
        self.reps = reps

    def get_tonnage(self) -> float:
        return (self.reps * self.weight)
    