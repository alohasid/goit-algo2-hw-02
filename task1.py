from typing import Tuple, List

def find_min_max(arr: List[int]) -> Tuple[int, int]:
    if not arr:
        raise ValueError("Масив не може бути порожнім")

    def helper(left: int, right: int) -> Tuple[int, int]:
        # Базовий випадок: один елемент
        if left == right:
            return arr[left], arr[left]

        # Базовий випадок: два елементи
        if right == left + 1:
            return (min(arr[left], arr[right]), max(arr[left], arr[right]))

        # Розділяємо масив на дві частини
        mid = (left + right) // 2

        # Рекурсивно знаходимо min/max у лівій та правій половинах
        left_min, left_max = helper(left, mid)
        right_min, right_max = helper(mid + 1, right)

        # Об'єднуємо результати
        return (min(left_min, right_min), max(left_max, right_max))

    return helper(0, len(arr) - 1)

if __name__ == "__main__":
    arr = [7, 2, 5, 1, 9, 3]
    print(find_min_max(arr))  # (1, 9)