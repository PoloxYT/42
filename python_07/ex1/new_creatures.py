from ex0.creature import Creature
from .heal import HealCapability
from .transform import TransformCapability


class Sproutling(Creature, HealCapability):
    def __init__(self) -> None:
        super().__init__("Sproutling", "Grass")

    def attack(self) -> str:
        return ("Sproutling uses Vine Whip!")

    def heal(self) -> str:
        return ("Sproutling heals itself for a small amount")


class Bloomelle(Creature, HealCapability):
    def __init__(self) -> None:
        super().__init__("Bloomelle", "Grass/Fairy")

    def attack(self) -> str:
        return ("Bloomelle uses Petal Dance!")

    def heal(self) -> str:
        return ("Bloomelle heals itself and others for a large amount")


class Shiftling(Creature, TransformCapability):
    def __init__(self) -> None:
        super().__init__("Shiftling", "Normal")
        self.state = "normal"

    def attack(self) -> str:
        if self.state == "normal":
            return ("Shiftling attacks normally.")
        else:
            return ("Shiftling performs a boosted strike!")

    def transform(self) -> str:
        self.state = "transformed"
        return ("Shiftling shifts into a sharper form!")

    def revert(self) -> str:
        self.state = "normal"
        return ("Shiftling returns to normal.")

    def heal(self) -> str:
        return ("Bloomelle heals itself and others for a large amount")


class Morphagon(Creature, TransformCapability):
    def __init__(self) -> None:
        super().__init__("Morphagon", "Normal/Dragon")
        self.state = "normal"

    def attack(self) -> str:
        if self.state == "normal":
            return ("Morphagon attacks normally.")
        else:
            return ("Morphagon unleashes a devastating morph strike!")

    def transform(self) -> str:
        self.state = "transformed"
        return ("Morphagon morphs into a dragonic battle form!")

    def revert(self) -> str:
        self.state = "normal"
        return ("Morphagon stabilizes its form.")
