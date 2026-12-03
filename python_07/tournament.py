from ex2.battle_strategy import NormalStrategy, AggressiveStrategy
from ex2.battle_strategy import DefensiveStrategy, BattleStrategy
from ex1.new_factories import HealingCreatureFactory
from ex1.new_factories import TransformCreatureFactory
from ex0.factories import AquaFactory, FlameFactory
from ex0.creature import Creature


def battle(opponents: list[tuple[Creature, BattleStrategy]]) -> None:
    if opponents[0][1].__class__.__name__ == "AggressiveStrategy":
        strat = "aggressive"
    elif opponents[0][1].__class__.__name__ == "DefensiveStrategy":
        strat = "defensive"
    else:
        strat = "normal"
    print("*** Tournament ***")
    print(len(opponents), "involved")
    print("")
    print("* Battle *")
    print(opponents[0][0].describe())
    print(" vs.")
    print(opponents[1][0].describe())
    print(" now fight!")
    if opponents[0][1].is_valid(opponents[0][0]) is False:
        print("Battle error, aborting tournament: ", end="")
        name = opponents[0][0].__class__.__name__
        print(f"Invalid Creature '{name}' ", end="")
        print(f"for this {strat} strategy")
    elif opponents[1][1].is_valid(opponents[1][0]) is False:
        name = opponents[1][0].__class__.__name__
        print("Battle error, aborting tournament: ", end="")
        print(f"Invalid Creature '{name}' ", end="")
        print(f"for this {strat} strategy")
    else:
        if len(opponents) == 2:
            opponents[0][1].act(opponents[0][0])
            opponents[1][1].act(opponents[1][0])
        elif len(opponents) > 2:
            i = 0
            j = 1
            jsave = 1
            while i < len(opponents):
                while j < len(opponents):
                    if (j != 1):
                        print("")
                        print("* Battle *")
                        print(opponents[i][0].describe())
                        print(" vs.")
                        print(opponents[j][0].describe())
                        print(" now fight!")
                    opponents[i][1].act(opponents[i][0])
                    opponents[j][1].act(opponents[j][0])
                    j += 1
                jsave += 1
                j = jsave
                i += 1


aquafac = AquaFactory()
flamefac = FlameFactory()
healfac = HealingCreatureFactory()
transformfac = TransformCreatureFactory()
normal = NormalStrategy()
defensive = DefensiveStrategy()
aggressive = AggressiveStrategy()
fighter1 = aquafac.create_base()
fighter2 = aquafac.create_evolved()
fighter3 = flamefac.create_base()
fighter4 = flamefac.create_evolved()
fighter5 = healfac.create_base()
fighter6 = healfac.create_evolved()
fighter7 = transformfac.create_base()
fighter8 = transformfac.create_evolved()
print("Tournament 0 (basic))")
print(" [ (Flameling+Normal), (Healing+Defensive) ]")
battle([(fighter3, normal), (fighter5, defensive)])
print("")
print("Tournament 1 (error)")
print(" [ (Flameling+Aggressive), (Healing+Defensive) ]")
battle([(fighter3, aggressive), (fighter5, defensive)])
print("")
print("Tournament 2 (multiple)")
print(" [ (Aquabub+Normal), (Healing+Defensive), (Transform+Aggressive) ]")
battle([(fighter1, normal), (fighter5, defensive), (fighter7, aggressive)])
