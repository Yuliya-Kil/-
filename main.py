from datetime import datetime
from application.salary import calculate_salary
from application.db.people import get_employees

if __name__ == '__main__':
    # Выводим текущую дату и время
    now = datetime.now()
    print(f"Сегодняшняя дата: {now.strftime('%Y-%m-%d')}")

    # Вызываем наши функции
    calculate_salary()
    get_employees()