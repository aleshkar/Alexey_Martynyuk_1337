"""
Главный файл проекта
Автор: Алексей Мартынюк
"""

def hello():
    """Приветствие"""
    print("Добро пожаловать в проект!")
    return "Hello World!"


if __name__ == "__main__":
    result = hello()
    print(f"Результат: {result}")