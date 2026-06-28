import json
import os
import sys

class Portfolio:
    def __init__(self, data_file):
        self.data_file = data_file
        self.data = self.load_data()
        self.menu_mapping = {
            "1": "about",
            "2": "goal",
            "3": "story",
            "4": "mentor",
            "5": "path",
            "6": "hobbies",
            "7": "projects",
            "8": "github"
        }

    def load_data(self):
        if not os.path.exists(self.data_file):
            print(f"Ошибка: Файл {self.data_file} не найден!")
            sys.exit(1)
        with open(self.data_file, "r", encoding="utf-8") as f:
            return json.load(f)

    def print_header(self, text):
        line = "=" * 50
        print(f"\n{line}")
        print(f"{text.upper().center(50)}")
        print(f"{line}")

    def show_block(self, key):
        block = self.data.get(key)
        if block:
            self.print_header(block["title"])
            print(f"\n{block['text']}\n")
            input("Нажмите Enter, чтобы вернуться в меню...")
        else:
            print("Ошибка: Данные не найдены.")

    def display_menu(self):
        os.system('cls' if os.name == 'nt' else 'clear') 
        print("=" * 50)
        print("   ЭЛЕКТРОННОЕ ПОРТФОЛИО «ОБО МНЕ» (ООП v1.0)   ")
        print("=" * 50)
        print("1. О себе")
        print("2. Моя цель")
        print("3. Как я пришел в IT")
        print("4. Мой ментор")
        print("5. Точка А -> Точка Б")
        print("6. Хобби и интересы")
        print("7. Мои лучшие работы")
        print("8. Ссылка на GitHub")
        print("0. Выход из программы")
        print("=" * 50)

    def run(self):
        while True:
            self.display_menu()
            choice = input("Выберите пункт меню (0-8): ").strip()

            if choice == "0":
                print("\nСпасибо за просмотр! Удачи в CapEducation! 🚀")
                break
            elif choice in self.menu_mapping:
                key = self.menu_mapping[choice]
                self.show_block(key)
            else:
                print("\nНекорректный ввод! Пожалуйста, введите число от 0 до 8.")
                input("Нажмите Enter, чтобы попробовать снова...")

if __name__ == "__main__":
    my_portfolio = Portfolio("portfolio_data.json")
    my_portfolio.run()