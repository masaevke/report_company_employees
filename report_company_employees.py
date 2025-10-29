import urllib.request
import csv
from collections import defaultdict


def read_csv_data(filename: str = "Corp_Summary.csv") -> list:
    """
    исправил переусложнение со ссылкой, читаю теперь только файл рядом
    """
    with open(filename, "r", encoding="utf-8") as file:
        return list(csv.DictReader(file, delimiter=";"))


def show_hierarchy(data: list):
    """
    без глобальной переменной, выводит иерархию департаментов и отделов
    """
    hierarchy = defaultdict(set)

    for row in data:
        dept = row["Департамент"]
        team = row["Отдел"]
        hierarchy[dept].add(team)

    print("Иерархия:")
    print("-" * 40)

    for dept in sorted(hierarchy.keys()):
        print(f"Департамент: {dept}")
        for team in sorted(hierarchy[dept]):
            print(f"  - Команда: {team}")
        print()


def report(data: list):
    """
    Выводит сводный отчёт по департаментам:
     - название
     - численность
     - вилка зарплат (мин – макс)
     - средняя зарплата
    """
    dept_salaries = defaultdict(list)

    for row in data:
        dept = row["Департамент"]
        salary = int(row["Оклад"])
        dept_salaries[dept].append(salary)

    print("Сводный отчёт по департаментам:")
    print("-" * 60)

    for dept in sorted(dept_salaries.keys()):
        salaries = dept_salaries[dept]
        count_employees = len(salaries)
        min_salary = min(salaries)
        max_salary = max(salaries)
        avg_salary = sum(salaries) / len(salaries)

        print(f"Департамент: {dept}")
        print(f"  Численность: {count_employees}")
        print(f"  Вилка зарплат: {min_salary} – {max_salary}")
        print(f"  Средняя зарплата: {avg_salary:.2f}")
        print()


def download(data: list, filename: str = "report_company_employees.csv"):
    """
    Функция создаёт сводный отчёт по департаментам и сохраняет его в CSV-файл
    """
    dept_salaries = defaultdict(list)

    for row in data:
        dept = row["Департамент"]
        salary = int(row["Оклад"])
        dept_salaries[dept].append(salary)

    rows = []

    for dept in sorted(dept_salaries.keys()):
        salaries = dept_salaries[dept]
        count_employees = len(salaries)
        min_salary = min(salaries)
        max_salary = max(salaries)
        avg_salary = round(sum(salaries) / len(salaries), 2)

        rows.append(
            {
                "Департамент": dept,
                "Численность": count_employees,
                "Мин. зарплата": min_salary,
                "Макс. зарплата": max_salary,
                "Средняя зарплата": avg_salary,
            }
        )

    with open(filename, mode="w", encoding="utf-8", newline="") as file:
        fieldnames = [
            "Департамент",
            "Численность",
            "Мин. зарплата",
            "Макс. зарплата",
            "Средняя зарплата",
        ]
        writer = csv.DictWriter(file, fieldnames=fieldnames, delimiter=";")
        writer.writeheader()
        writer.writerows(rows)

    print(f"Сводный отчёт сохранён в файл: {filename}")


def main_menu():
    """
    меню программы
    """
    data = read_csv_data()

    while True:
        print("Выберите, какое действие произвести (укажите одну цифру):")
        print("1 - Показать иерархию")
        print("2 - Показать сводный отчет")
        print("3 - Скачать сводный отчет")
        print("0 - Выйти")
        choice = input(">>> ")

        if choice == "1":
            show_hierarchy(data)
        elif choice == "2":
            report(data)
        elif choice == "3":
            download(data)
        elif choice == "0":
            print("Выход.")
            break
        else:
            print("Неверный ввод. Попробуйте снова.")
        print()


if __name__ == "__main__":
    main_menu()
