from typing import List, Dict
from dataclasses import dataclass
from operator import attrgetter

@dataclass
class PrintJob:
    id: str
    volume: float
    priority: int
    print_time: int

@dataclass
class PrinterConstraints:
    max_volume: float
    max_items: int

def optimize_printing(print_jobs: List[Dict], constraints: Dict) -> Dict:
    # Перетворюємо словники в об'єкти dataclass
    jobs = [PrintJob(**job) for job in print_jobs]

    # Сортуємо за пріоритетом (1 — першими), потім за часом друку (зростання)
    jobs.sort(key=lambda j: (-j.priority, j.print_time))

    printer = PrinterConstraints(**constraints)
    print_order = []
    total_time = 0

    i = 0
    while i < len(jobs):
        current_group = []
        current_volume = 0.0

        # Додаємо моделі в групу, поки не досягнемо обмежень
        while i < len(jobs):
            job = jobs[i]

            if (current_volume + job.volume <= printer.max_volume and
                len(current_group) < printer.max_items):
                current_group.append(job)
                current_volume += job.volume
                i += 1
            else:
                break

        if not current_group:
            # Якщо жодна модель не може бути надрукована (занадто велика)
            # друкуємо її окремо
            job = jobs[i]
            current_group = [job]
            current_volume = job.volume
            i += 1

        # Додаємо ID моделей у порядку друку
        for job in current_group:
            print_order.append(job.id)

        # Час друку групи — максимальний час серед моделей у групі
        group_time = max(job.print_time for job in current_group)
        total_time += group_time

    return {
        "print_order": print_order,
        "total_time": total_time
    }

# Тестування (з вашого шаблону)
def test_printing_optimization():
    constraints = {
        "max_volume": 300,
        "max_items": 2
    }

    # Тест 1: однаковий пріоритет
    test1_jobs = [
        {"id": "M1", "volume": 100, "priority": 1, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 1, "print_time": 150}
    ]

    # Тест 2: різні пріоритети
    test2_jobs = [
        {"id": "M1", "volume": 100, "priority": 2, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 3, "print_time": 150}
    ]

    # Тест 3: перевищення обмежень
    test3_jobs = [
        {"id": "M1", "volume": 250, "priority": 1, "print_time": 180},
        {"id": "M2", "volume": 200, "priority": 1, "print_time": 150},
        {"id": "M3", "volume": 180, "priority": 2, "print_time": 120}
    ]

    print("Тест 1 (однаковий пріоритет):")
    result1 = optimize_printing(test1_jobs, constraints)
    print(f"Порядок друку: {result1['print_order']}")
    print(f"Загальний час: {result1['total_time']} хвилин")

    print("\nТест 2 (різні пріоритети):")
    result2 = optimize_printing(test2_jobs, constraints)
    print(f"Порядок друку: {result2['print_order']}")
    print(f"Загальний час: {result2['total_time']} хвилин")

    print("\nТест 3 (перевищення обмежень):")
    result3 = optimize_printing(test3_jobs, constraints)
    print(f"Порядок друку: {result3['print_order']}")
    print(f"Загальний час: {result3['total_time']} хвилин")

if __name__ == "__main__":
    test_printing_optimization()