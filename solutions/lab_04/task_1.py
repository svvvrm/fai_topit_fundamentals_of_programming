from task_2 import StepRange


def consume(iterable) -> list:
    """Собирает элементы iterable, вручную используя iter() и next()."""

    result = []
    iterator = iter(iterable)

    while True:
        try:
            result.append(
                next(iterator)
            )
        except StopIteration:
            break

    return result

def my_enumerate(iterable, start=0):
    counter = start
    result = []
    iterator = iter(iterable)

    while True:
        try:
            result.append(
                (counter, next(iterator))
            )

            counter += 1
            
        except StopIteration:
            break

    return result

def my_zip(first, second):
    result = []
    iterator_first = iter(first)
    iterator_second = iter(second)

    while True:
        try:
            result.append(
                (next(iterator_first), next(iterator_second) )
            )
        except StopIteration:
            break

    return result


if __name__ == "__main__":
    values = [10, 20, 30]
    iterator = iter(values)

    print(iterator is values)
    print(iter(iterator) is iterator)
    print(next(iterator))
    print(next(iterator))
    print(next(iterator))

    # raises StopIteration
    # print(next(iterator))
    
    used_iterator = iter([1, 2, 3])
    next(used_iterator)

    scenarios = [
        {
            "name": "list",
            "iterable": [1, 2, 3]
        },
        {
            "name": "tuple",
            "iterable": (1, 2, 3)
        },
        {
            "name": "string",
            "iterable": "123"
        },
        {
            "name": "range",
            "iterable": range(1, 4)
        },
        {
            "name": "used iterator",
            "iterable": used_iterator
        }
    ]

    for scenario in scenarios:
        iterable = scenario["iterable"]

        result = consume(iterable)

        print("scenario: ", scenario["name"])
        print("iterable: ", iterable)
        print("result: ", result)
        print()

    test_list = [1, 3, 4]
    test_list_iter = iter(test_list)

    consume(test_list)
    consume(test_list_iter)

    print("used list:", consume(test_list))
    print("used iterator:", consume(test_list_iter))
    print()


    # practical extension
    scenarios_enumerate = [
        {
            "name": "list",
            "iterable": ["first", "second", "third"]
        },
        {
            "name": "string",
            "iterable": "fst"
        },
        {
            "name": "generator",
            "iterable": range(1, 4)
        },
        {
            "name": "StepRange",
            "iterable": StepRange(1, 4, 1)
        }
    ]

    scenarios_zip = [
        {
            "name": "list",
            "iterable_left": ["first", "second", "third"],
            "iterable_right": ["1", "2", "3"]
        },
        {
            "name": "string",
            "iterable_left": "fst",
            "iterable_right": "tsf"
        },
        {
            "name": "generator",
            "iterable_left": (x for x in range(1, 4)),
            "iterable_right": (x for x in range(4, 100))
        },
        {
            "name": "StepRange",
            "iterable_left": StepRange(1, 4, 1),
            "iterable_right": StepRange(1, 90, 3)
        }
    ]

    print("testing my_enumerate()...")
    for scenario in scenarios_enumerate:
        result = my_enumerate(
            iterable=scenario["iterable"],
            start=3
        )

        print("scenario: ", scenario["name"])
        print("start: 3")
        print("iterable: ", scenario["iterable"])
        print("result: ", result)
        print()

    print("testing my_zip()...")
    for scenario in scenarios_zip:
        result = my_zip(
            first=scenario["iterable_left"],
            second=scenario["iterable_right"]
        )

        print("scenario: ", scenario["name"])
        print("first: ", scenario["iterable_left"])
        print("second: ", scenario["iterable_right"])
        print("result: ", result)
        print()