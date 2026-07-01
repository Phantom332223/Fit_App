from datetime import date
from src.api.app_api import AppAPI

class ConsoleInterface:
    def __init__(self, api: AppAPI):
        self.api = api

    def run(self):
        self.api.load_data()
        self.main_menu()
        self.api.save_data()

    def main_menu(self):
        while True:
            print("\n1) Начать тренировку")
            print("2) Просмотр и редактирование тренировок")
            print("3) Управление упражнениями")
            print("4) Выход")
            choice = input("Выберите действие: ")

            if choice == "1":
                self.start_workout()
            elif choice == "2":
                self.get_workout()
            elif choice == "3":
                self.menu_of_exercises()
            elif choice == "4":
                break
            else:
                print("Unknown command")

    def start_workout(self):
        id_workout = self.api.create_workout(date.today())
        self._workout_menu(id_workout)

    def edit_workout(self, id_workout: int):
        self._workout_menu(id_workout)

    def _workout_menu(self, id_workout: int):
        while True:
            print("\n1) Добавить подход")
            print("2) Удалить подход")
            print("3) Изменить подход")
            print("4) Посмотреть список подходов")
            print("5) Изменить заметку тренировки")
            print("6) Удалить тренировку")
            print("7) Завершить тренировку")
            choice = input("Выберите действие: ")

            if choice == "1":
                exercise_name = input("Введите название упражнения: ")
                exercise_id = self._find_exercise_by_name(exercise_name)
                if exercise_id is not None:
                    weight = self._get_float_input("Введите вес: ", 0.0)
                    reps = self._get_int_input("Введите количество повторений: ", 0)
                    self.api.add_set(id_workout, exercise_id, weight, reps)
                    print("Подход успешно добавлен")
                else:
                    print("Упражнение с таким названием отсутствует в списке упражнений")

            elif choice == "2":
                self.print_sets_info(id_workout)
                set_number = self._get_int_input("Введите номер подхода для удаления или 0 для отмены: ", 0)
                if set_number != 0:
                    set_id = self._get_set_id_by_index(id_workout, set_number)
                    if set_id is not None:
                        try:
                            self.api.delete_set(id_workout, set_id)
                            print("Подход успешно удалён")
                        except ValueError as e:
                            print(f"Ошибка: {e}")
                    else:
                        print("Подход с таким номером не найден")

            elif choice == "3":
                self.print_sets_info(id_workout)
                set_number = self._get_int_input("Введите номер подхода для изменения или 0 для отмены: ", 0)
                if set_number != 0:
                    set_id = self._get_set_id_by_index(id_workout, set_number)
                    if set_id is not None:
                        new_exercise_name = input("Введите новое название упражнения: ")
                        new_exercise_id = self._find_exercise_by_name(new_exercise_name)

                        if new_exercise_id is not None:
                            new_weight = self._get_float_input("Введите новый вес: ", 0.0)
                            new_reps = self._get_int_input("Введите новое количество повторений: ", 0)
                            try:
                                self.api.change_set(id_workout, set_id, new_exercise_id, new_weight, new_reps)
                                print("Подход успешно изменён")
                            except ValueError as e:
                                print(f"Ошибка: {e}")
                        else:
                            print("Упражнение с таким названием отсутствует в списке упражнений")
                    else:
                        print("Подход с таким номером не найден")

            elif choice == "4":
                self.print_sets_info(id_workout)

            elif choice == "5":
                new_notes = input("Введите новую заметку для тренировки: ")
                self.api.update_workout_notes(id_workout, new_notes)
                print("Заметка тренировки обновлена")

            elif choice == "6":
                confirm = input("Вы уверены, что хотите удалить тренировку целиком? (да/нет): ")
                if confirm.strip().lower() in ("да", "yes", "y"):
                    self.api.delete_workout(id_workout)
                    print("Тренировка удалена")
                    break
                else:
                    print("Удаление отменено")

            elif choice == "7":
                print("Тренировка завершена!")
                break
            else:
                print("Unknown command")


    def print_sets_info(self, id_workout: int) -> None:
        sets = self.api.get_workout_sets_with_names(id_workout)
        if not sets:
            print("Нет подходов в этой тренировке")
            return
        print("\nСписок подходов:")
        for i, workout_set in enumerate(sets, start=1):
            print(f"{i}) {workout_set['exercise_name']} : {workout_set['weight']} -- {workout_set['reps']}")

    def get_workout(self):
        workouts = self.api.list_workouts()
        if not workouts:
            print("Нет сохранённых тренировок")
            return
        print("\nСписок тренировок:")
        for n, workout in enumerate(workouts, start=1):
            print(f"{n}) {workout['date']}, {workout['notes']}")
            sets = self.api.get_workout_sets_with_names(workout["id"])
            for i, workout_set in enumerate(sets, start=1):
                print(f"   {i}) {workout_set['exercise_name']} : {workout_set['weight']} -- {workout_set['reps']}")

        workout_number = self._get_int_input(
            "\nВведите номер тренировки для редактирования или 0, чтобы вернуться назад: ", 0
        )
        if workout_number == 0:
            return
        if 1 <= workout_number <= len(workouts):
            workout_id = workouts[workout_number - 1]["id"]
            self.edit_workout(workout_id)
        else:
            print("Тренировка с таким номером не найдена")

    def menu_of_exercises(self):
        while True:
            print("\n1) Список упражнений")
            print("2) Добавить упражнение")
            print("3) Удалить упражнение")
            print("4) Изменить упражнение")
            print("5) Вернуться в главное меню")
            choice = input("Выберите действие: ")

            if choice == "1":
                exercises = self.api.list_exercises()
                if not exercises:
                    print("Список упражнений пуст")
                else:
                    print("\nСписок упражнений:")
                    for n, exercise in enumerate(exercises, start=1):
                        print(f"{n}) {exercise['name']}")

            elif choice == "2":
                name = input("Введите название упражнения для добавления: ")
                if self._find_exercise_by_name(name) is not None:
                    print("Данное упражнение уже находится в списке упражнений")
                else:
                    self.api.add_exercise(name)
                    print(f"Упражнение '{name}' успешно добавлено")

            elif choice == "3":
                name = input("Введите название упражнения для удаления: ")
                deleted_exercise_id = self._find_exercise_by_name(name)
                if deleted_exercise_id is not None:
                    self.api.delete_exercise(deleted_exercise_id)
                    print(f"Упражнение '{name}' удалено!")
                else:
                    print("Упражнение с таким названием отсутствует в списке упражнений")

            elif choice == "4":
                name = input("Введите название упражнения для изменения: ")
                changed_exercise_id = self._find_exercise_by_name(name)
                if changed_exercise_id is not None:
                    new_name = input("Введите новое название упражнения: ")
                    self.api.rename_exercise(changed_exercise_id, new_name)
                    print(f"Упражнение переименовано в '{new_name}'!")
                else:
                    print("Упражнение с таким названием отсутствует в списке упражнений")

            elif choice == "5":
                break
            else:
                print("Unknown command")

    def _get_int_input(self, prompt: str, default: int = 0) -> int:
        while True:
            value = input(prompt)
            if value.strip() == "":
                return default
            try:
                num = int(value)
            except ValueError:
                print("Ошибка: введите целое неотрицательное число (или оставьте пустым для значения по умолчанию)")
                continue
            if num < 0:
                print("Ошибка: значение должно быть неотрицательным")
                continue
            return num

    def _get_float_input(self, prompt: str, default: float = 0.0) -> float:
        while True:
            value = input(prompt)
            if value.strip() == "":
                return default
            try:
                num = float(value)
            except ValueError:
                print("Ошибка: введите вещественное число (или оставьте пустым для значения по умолчанию)")
                continue
            if num < 0:
                print("Ошибка: значение должно быть неотрицательным")
                continue
            return num

    def _find_exercise_by_name(self, name: str) -> int | None:
        for exercise in self.api.list_exercises():
            if exercise["name"].lower() == name.lower():
                return exercise["id"]
        return None

    def _get_set_id_by_index(self, workout_id: int, index: int) -> int | None:
        sets = self.api.get_workout_sets_with_names(workout_id)
        if not sets:
            return None
        if 1 <= index <= len(sets):
            return sets[index - 1]["id"]
        return None