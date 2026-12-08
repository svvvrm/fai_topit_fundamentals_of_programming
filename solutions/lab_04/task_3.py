from typing import Iterable
from collections.abc import Iterator
import tracemalloc


def read_measurements(lines: Iterable[str]) -> Iterator[float]:
    """Преобразует непустые строки в вещественные числа."""

    for line in lines:
        if line != "":
            yield float(line)

def filter_range(
        values: Iterable[float | int],
        minimum: float,
        maximum: float
    ) -> Iterator[float | int]:
    """Пропускает только значения из закрытого диапазона."""

    for value in values:
        if minimum <= value <= maximum:
            yield value

def moving_average(
        values: Iterable[int | float],
        window_size: int
    ) -> Iterator[float | int]:
    """Выдает скользящее среднее для заданного размера окна."""

    if window_size < 1:
        raise ValueError("window size must be greater than 0")

    window = []

    for value in values:
        if len(window) < window_size:
            window.append(value)

            if len(window) == window_size:
                yield sum(window) / window_size

        else:
            window.append(value)
            window.pop(0)

            yield sum(window) / window_size

def take(n: int, iterable: Iterable) -> Iterator:
    """Выдает не более n первых элементов."""

    if n < 0:
        raise ValueError("n must not be negative")

    if n == 0:
        return

    count = 0

    for item in iterable:
        yield item

        count += 1

        if count == n:
            return

def drop(n: int, iterable: Iterable) -> Iterator:
    """Пропускает n первых элементов и выдает остальные."""

    if n < 0:
        raise ValueError("n must not be negative")

    skipped = 0

    for item in iterable:
        if skipped < n:
            skipped += 1

            continue

        yield item

def batch(iterable: Iterable, size: int) -> Iterator[list]:
    """Группирует элементы в списки по size штук."""

    if size < 1:
        raise ValueError("size must be greater than 0")

    current = []
    for item in iterable:
        current.append(item)
        if len(current) == size:
            yield current
            current = []

    if current:
        yield current

def lazy_version() -> float:
    """Демонстрационный сценарий обработки последовательности через генераторы"""
    lines = (str(i % 30) for i in range(100_000))

    pipeline = moving_average(
        values=filter_range(
            values=read_measurements(lines),
            minimum=10.0,
            maximum=20.0
        ),
        window_size=2
    )

    return sum(pipeline)

def eager_version() -> float:
    """Демонстрационный сценарий обработки последовательности через создание списков"""
    lines = [str(i % 30) for i in range(100_000)]
    numbers = [float(line) for line in lines if line != ""]
    filtered = [x for x in numbers if 10.0 <= x <= 20.0]
    averages = [
        (filtered[i] + filtered[i + 1]) / 2
        for i in range(len(filtered) - 1)
    ]
    return sum(averages)

def measure_peak(func) -> tuple[float, int]:
    """Измрение использования памяти переданной функции"""
    tracemalloc.start()
    result = func()
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return result, peak


if __name__ == "__main__":
    raw_lines = ["10.0", "", "12.5", "100.0", "11.5", "13.0", "9.5"]

    conveyor = moving_average(
        values=filter_range(
            values=read_measurements(raw_lines),
            minimum=10.0,
            maximum=20.0
        ),
        window_size=2
    )

    first_two = [next(conveyor), next(conveyor)]
    print("Первые два значения:", first_two)

    rest = list(conveyor)
    print("Оставшиеся значения:", rest)

    print("Повторный обход исчерпанного генератора:", list(conveyor))

    new_conveyor = moving_average(
        values=filter_range(
            values=read_measurements(raw_lines),
            minimum=10.0,
            maximum=20.0
        ),
        window_size=2
    )

    print("Новый конвейер:", list(new_conveyor))
    print("Новый конвейер:", list(new_conveyor))

    squares_of_even = [x ** 2 for x in range(1, 21) if x % 2 == 0]
    print("Квадраты четных:", squares_of_even)

    strings = ["abc", "", "de", "fghi", "jk", "", "lmn"]
    lengths = {len(s) for s in strings if s}
    print("Множество длин непустых строк:", lengths)

    squares_dict = {x: x ** 2 for x in range(1, 11)}
    print("Словарь квадратов:", squares_dict)

    big_sum = sum(x ** 2 for x in range(1_000_000))
    print("Сумма квадратов:", big_sum)


    # practical extension
    print("take(3):", list(take(3, range(100))))
    print("drop(97):", list(drop(97, range(100))))
    print("batch(size=4):", list(batch(range(10), 4)))


    lines = (str(10 + i % 8) for i in range(100))
    pipeline = moving_average(
            values=filter_range(
                values=read_measurements(lines),
                minimum=10.0,
                maximum=20.0
            ),
            window_size=2
        )
    
    processed = drop(2, pipeline)
    packets = take(3, batch(processed, 5))

    for number, packet in enumerate(packets, start=1):
        print(f"Пакет {number}:", packet)

    lazy_result, lazy_peak = measure_peak(lazy_version)
    eager_result, eager_peak = measure_peak(eager_version)

    print(f"Ленивый конвейер: пик {lazy_peak / 1024:.2f} КиБ")
    print(f"Со списками на каждом этапе: пик {eager_peak / 1024:.2f} КиБ")