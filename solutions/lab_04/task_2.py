from typing import Any, Self


class StepRangeIterator:
    """Итератор для класса StepRange"""
    def __init__(self, start: int, stop: int, step: int) -> None:
        if not isinstance(start, int):
            raise ValueError("Start must be integer")

        if not isinstance(stop, int):
            raise ValueError("Stop must be integer")

        if not isinstance(step, int):
            raise ValueError("Step must be integer")

        if step == 0:
            raise ValueError("Step must not be equal 0")
        
        self._start = start
        self._stop = stop
        self._step = step
        self._current = self._start
        
    def __iter__(self) -> Self:
        return self

    def __next__(self) -> int:
        result = self._current

        if self._step > 0 and self._current < self._stop:
            self._current += self._step

        elif self._step > 0 and self._current >= self._stop:
            raise StopIteration

        if self._step < 0 and self._current > self._stop:
            self._current += self._step

        elif self._step < 0 and self._current <= self._stop:
            raise StopIteration

        return result
        
    
class StepRange:
    """Арифметическая последовательность с заданным началом, концом и шагом"""
    def __init__(self, start: int, stop: int, step: int) -> None:
        if not isinstance(start, int):
            raise ValueError("Start must be integer")

        if not isinstance(stop, int):
            raise ValueError("Stop must be integer")

        if not isinstance(step, int):
            raise ValueError("Step must be integer")

        if step == 0:
            raise ValueError("Step must not be equal 0")
        
        self._start = start
        self._stop = stop
        self._step = step

    def __iter__(self) -> StepRangeIterator:
        return StepRangeIterator(self._start, self._stop, self._step)

    def __len__(self) -> int:
        if self._step > 0:
            return max(0, (self._stop - self._start + self._step - 1) // self._step)
        
        return max(0, (self._start - self._stop - self._step - 1) // -self._step)

    def __repr__(self) -> str:
        return f"StepRange({self._start}, {self._stop}, {self._step})"

    def __contains__(self, item: Any) -> bool:
        if not isinstance(item, int):
            return False
        
        if self._step > 0:
            in_bounds = self._start <= item < self._stop
        else:
            in_bounds = self._stop < item <= self._start

        return in_bounds and (item - self._start) % self._step == 0


if __name__ == "__main__":
    print(list(StepRange(0, 5, 1)))
    print(list(StepRange(5, 0, -1)))
    print(list(StepRange(0, 0, 1)))
    print(list(StepRange(0, 5, -1)))


    step_range1 = iter(StepRange(1, 6, 2))
    step_range2 = iter(StepRange(1, 6, 2))

    print(next(step_range1))
    print(next(step_range2))
    print(next(step_range1))
    print(next(step_range2))
    print(next(step_range1))
    print(next(step_range2))


    # practical extension
    step_range = StepRange(1, 6, 2)

    print(step_range)
    print(len(step_range))
    print(1 in step_range)
    print(2 in step_range)
    print(7 in step_range)