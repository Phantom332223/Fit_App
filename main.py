from src.core.diary.training_diary import TrainingDiary
from src.api.app_api import AppAPI
from src.interfaces.cli.menu import ConsoleInterface

def main():
    diary = TrainingDiary()
    api = AppAPI(diary)
    app = ConsoleInterface(api)
    app.run()

if __name__ == "__main__":
    main()