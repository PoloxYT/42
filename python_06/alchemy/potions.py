from elements import create_fire, create_water
from .elements import create_air, create_earth


def healing_potion() -> str:
    earth = create_earth()
    return f"Healing potion brewed with '{earth}' and '{create_air()}'"


def strength_potion() -> str:
    fire = create_fire()
    return f"Strength potion brewed with '{fire}' and '{create_water()}'"
