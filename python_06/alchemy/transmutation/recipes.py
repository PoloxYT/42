from alchemy.potions import strength_potion
from ..elements import create_air
import elements


def lead_to_gold() -> str:
    recipe_name = "Recipe transmuting Lead to Gold:"
    air = create_air()
    strength = strength_potion()
    fire = elements.create_fire()
    return f"{recipe_name} brew '{air}' and '{strength}' mixed with '{fire}'"
