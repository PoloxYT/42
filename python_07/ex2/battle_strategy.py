from abc import ABC, abstractmethod
from ex1.transform import TransformCapability
from ex1.heal import HealCapability
from typing import Any


class BattleStrategy(ABC):
    @abstractmethod
    def act(self, creature: Any) -> None:
        pass

    @abstractmethod
    def is_valid(self, creature: Any) -> bool:
        pass


class NormalStrategy(BattleStrategy):
    def __init__(self) -> None:
        self.suitable = "everyone"

    def act(self, creature: Any) -> None:
        print(creature.attack())

    def is_valid(self, creature: Any) -> bool:
        return True


class AggressiveStrategy(BattleStrategy):
    def __init__(self) -> None:
        self.suitable = "transformers"

    def act(self, creature: Any) -> None:
        print(creature.attack())
        print(creature.transform())
        print(creature.attack())
        print(creature.revert())

    def is_valid(self, creature: Any) -> bool:
        if isinstance(creature, TransformCapability):
            return True
        else:
            return False


class DefensiveStrategy(BattleStrategy):
    def __init__(self) -> None:
        self.suitable = "healers"

    def act(self, creature: Any) -> None:
        print(creature.attack())
        print(creature.heal())

    def is_valid(self, creature: Any) -> bool:
        if isinstance(creature, HealCapability):
            return True
        else:
            return False
