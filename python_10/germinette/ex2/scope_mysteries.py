from collections.abc import Callable
from typing import Any


def mage_counter() -> Callable:
    x = 0

    def count() -> int:
        nonlocal x
        x += 1
        return x
    return count


def spell_accumulator(initial_power: int) -> Callable:
    powr = initial_power

    def accumulator(power: int) -> int:
        nonlocal powr
        powr += power
        return powr
    return accumulator


def enchantment_factory(enchantment_type: str) -> Callable:

    def enchant(name: str) -> str:
        return f"{enchantment_type} {name}"
    return enchant


def memory_vault() -> dict[str, Callable]:
    stored = dict()

    def store(key: str, value: Any) -> None:
        nonlocal stored
        stored[key] = value

    def recall(key: str) -> str:
        try:
            return stored[key]
        except KeyError:
            return "Memory not found"
    return {'store': store, 'recall': recall}


if __name__ == "__main__":
    print("Testing mage counter...")
    counter1 = mage_counter()
    print("Call 1:", counter1())
    print("Call 2:", counter1())
    print("Call 3:", counter1())
    print("")
    print("Testing spell accumulator...")
    accumulator = spell_accumulator(7)
    print("Base 7, add 3:", accumulator(3))
    print("Base 7, add 2:", accumulator(2))
    print("")
    print("Testing enchantment factory...")
    flame_enchant = enchantment_factory("Flaming")
    electric_enchant = enchantment_factory("Electrical")
    print("Enchant factory 1 with Sword:", flame_enchant("Sword"))
    print("Enchant factory 2 with Bow:", electric_enchant("Bow"))
    print("")
    print("Testing memory vault...")
    funcs = memory_vault()
    funcs['store']('test', 7)
    print("Stored 7 at 'test', recall['test']:", funcs['recall']('test'))
