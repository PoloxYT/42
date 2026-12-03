import functools
import operator
from collections.abc import Callable
from typing import Any


def spell_reducer(spells: list[int], operation: str) -> int:
    if operation not in ("add", "multiply", "max", "min"):
        raise ValueError("Unknown operation provided")
    if len(spells) == 0:
        return 0
    if operation == "add":
        res = functools.reduce(operator.add, spells)
    elif operation == "multiply":
        res = functools.reduce(operator.mul, spells)
    elif operation == "max":
        res = functools.reduce(max, spells)
    elif operation == "min":
        res = functools.reduce(min, spells)
    else:
        raise ValueError("Unknown operation provided")
    return res


def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    flame = functools.partial(base_enchantment, 50, "fire")
    flaming = functools.partial(base_enchantment, 50, "ice")
    fire_aspect = functools.partial(base_enchantment, 50, "electrical")
    return {'flame': flame, 'flaming': flaming, 'fire_aspect': fire_aspect}


@functools.lru_cache()
def memoized_fibonacci(n: int) -> int:
    if n <= 0:
        return 0
    if n == 1:
        return 1
    return (memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2))


def spell_dispatcher() -> Callable[[Any], str]:

    @functools.singledispatch
    def base(value: Any) -> str:
        return "Unknown spell type"

    @base.register(int)
    def damage_spell(value: int) -> str:
        return f"{value} damage"

    @base.register(str)
    def enchantment(value: str) -> str:
        return f"{value}"

    @base.register(list)
    def multi_cast(values: list) -> str:
        res = list()
        for value in values:
            if isinstance(value, int):
                res.append(damage_spell(value))
            elif isinstance(value, str):
                res.append(enchantment(value))
            else:
                return "Unknown spell type"
        return f"{len(values)} spells"
    return base


if __name__ == "__main__":
    print("Testing spell reducer...")
    spells = [1, 7, 2, 3, 12, 28]
    try:
        print("Add:", spell_reducer(spells, "add"))
        print("Mul:", spell_reducer(spells, "multiply"))
        print("Min:", spell_reducer(spells, "min"))
        print("Max:", spell_reducer(spells, "max"))
        print("Unknown:", spell_reducer(spells, "divide"))
    except ValueError as e:
        print(e)
    spells = []
    print("Empty spells list:", spell_reducer(spells, "min"))
    print("")
    print("Testing partial enchanter...")

    def enchant(power: int, element: str, target: str) -> str:
        return f"{target} is now a {element} {target} with {power} power"
    enchant_book = partial_enchanter(enchant)
    print(enchant_book['flame']("bow"))
    print(enchant_book['flaming']("staff"))
    print(enchant_book['fire_aspect']("sword"))
    print("")
    print("Testing memoized fibonacci...")
    print("Fib(1):", memoized_fibonacci(1))
    print("Fib(3):", memoized_fibonacci(3))
    print("Fib(7):", memoized_fibonacci(7))
    print("Fib(12):", memoized_fibonacci(12))
    print("")
    print("Testing spell dispatcher...")
    spell_system = spell_dispatcher()
    print("Damage spell:", spell_system(7))
    print("Enchantment:", spell_system("fire"))
    print("Multi-cast:", spell_system([7, "fire"]))
    print("Unknown value:", spell_system(0.0))
