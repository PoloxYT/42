import alchemy.grimoire


if __name__ == "__main__":
    print("=== Kaboom 0 ===")
    print("Using grimoire module directly")
    name = "Fantasy"
    spell = alchemy.grimoire.light_spell_record(name, "Earth, wind and fire")
    print("Testing record light spell:", spell)
