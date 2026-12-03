from ex0 import AquaFactory, FlameFactory, CreatureFactory, Creature


def test_factory(factory: CreatureFactory) -> None:
    base = factory.create_base()
    evolved = factory.create_evolved()
    print(base.describe())
    print(base.attack())
    print(evolved.describe())
    print(evolved.attack())


def battle(blue: Creature, red: Creature) -> None:
    print(blue.describe())
    print(" vs.")
    print(red.describe())
    print(" fight!")
    print(blue.attack())
    print(red.attack())


print("Testing factory")
flamefac = FlameFactory()
test_factory(flamefac)
print("")
print("Testing factory")
aquafac = AquaFactory()
test_factory(aquafac)
print("")
print("Testing battle")
flameling = flamefac.create_base()
aquabub = aquafac.create_base()
battle(flameling, aquabub)
