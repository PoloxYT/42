from .elements import create_air  # noqa: F401
from .potions import strength_potion, healing_potion  # noqa: F401
from .transmutation import *  # noqa: F401,F403


def heal() -> str:
    return healing_potion()
