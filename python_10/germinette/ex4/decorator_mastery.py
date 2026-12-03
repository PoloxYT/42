from collections.abc import Callable
import functools
import time
from typing import Any
import random


def spell_timer(func: Callable) -> Callable:
    @functools.wraps(func)
    def calc_time() -> int:
        print(f"Casting {func.__name__}...")
        start_time = time.time()
        func()
        end_time = time.time()
        rounded = round(end_time - start_time, 3)
        print(f"Spell completed in {rounded} seconds")
    return calc_time


def power_validator(min_power: int) -> Callable:
    def decorator(func: Callable):
        @functools.wraps(func)
        def is_valid(*args, **kwargs) -> Any | str:
            if kwargs['power'] >= min_power:
                return func(*args, **kwargs)
            else:
                return "Insufficient power for this spell"
        return is_valid
    return decorator


def retry_spell(max_attempts: int) -> Callable:
    def decorator(func: Callable):
        @functools.wraps(func)
        def retry() -> str:
            n = 1
            while n <= max_attempts:
                try:
                    return func()
                except:
                    print(f"Spell failed, retrying... (attempt {n}/{max_attempts})")
                    n += 1
            return f"Spell casting failed after {max_attempts} attempts"
        return retry
    return decorator


class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        if len(name) < 3:
            return False
        minus = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l']
        minus += ['m', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x']
        minus += ['y', 'z']
        majus = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L']
        majus += ['M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X']
        majus += ['Y', 'Z']
        for letter in name:
            if letter not in minus:
                if letter not in majus:
                    if letter != " ":
                        return False
        return True

    @power_validator(10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return f"Successfully cast {spell_name} with {power} power"


if __name__ == "__main__":
    @spell_timer
    def fireball() -> None:
        i = 0
        print("Reloading...")
        while i < 7313712:
            i += 1
        print(f"Fireball thrown !")

    @power_validator(7)
    def lightning(power: int) -> None:
        return f"Your lightning destroyed {power} cities !"

    @retry_spell(3)
    def tsunami() -> str:
        i = random.randint(1, 3)
        if i == 1:
            return "A giant tsunami flood enemy's city"
        else:
            raise

    print("Testing spell timer...")
    fireball()
    print("")
    print("Testing power validator...")
    print(lightning(power = 1))
    print(lightning(power = 3))
    print(lightning(power = 7))
    print(lightning(power = 12))
    print("")
    print("Testing retrying spell...")
    print(tsunami())
    print("")
    print("Testing MageGuild...")
    dark_guild = MageGuild()
    light_guild = MageGuild()
    print(dark_guild.validate_mage_name("tot0"))
    print(light_guild.validate_mage_name("Gandalf The Grey"))
    print(dark_guild.cast_spell(spell_name = "avada kedavra", power = 5))
    print(light_guild.cast_spell(spell_name = "expeliarmus", power = 12))
