from collections.abc import Callable


def heal(target: str, power: int) -> str:
    return f"Heal restores {target} for {power} HP"


def fireball(target: str, power: int) -> str:
    return f"Fireball burned {target} {power} seconds"


def tsunami(target: str, power: int) -> str:
    return f"Tsunami destroyed {power} {target}'s cities"


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    return lambda target, power: (spell1(target, power), spell2(target, power))


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    return lambda target, power: base_spell(target, power * multiplier)


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    s = "Spell fizzled"
    c = condition
    sp = spell
    return lambda tar, pw: sp(tar, pw) if c(tar, pw) is True else s


def spell_sequence(spells: list[Callable]) -> Callable:
    return lambda target, power: [spell(target, power) for spell in spells]


if __name__ == "__main__":
    print("Testing spell combiner...")
    combined = spell_combiner(heal, fireball)
    print("Combined spell result:", combined("test", 7))
    print("")
    print("Testing power amplifier...")
    mega = power_amplifier(fireball, 3)
    print("Original:", fireball("test", 7), "Amplified:", mega("test", 7))
    print("")

    def cond(target: str, power: int) -> bool:
        return True

    def not_cond(target: str, power: int) -> bool:
        return False

    print("Testing conditional caster...")
    casted = conditional_caster(cond, heal)
    print("True:", casted("test", 7))
    not_casted = conditional_caster(not_cond, heal)
    print("False:", not_casted("test", 7))
    print("")
    print("Testing spell sequence...")
    all_combined = spell_sequence([heal, fireball, tsunami])
    print("Sequence:", all_combined("test", 7))
