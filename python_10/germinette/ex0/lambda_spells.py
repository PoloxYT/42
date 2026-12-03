def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return sorted(artifacts, key=lambda art: art["power"], reverse=True)


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return list(filter(lambda mage: mage['power'] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda spell: f"* {spell} *", spells))


def mage_stats(mages: list[dict]) -> dict:
    maximum = max(mages, key=lambda mage: mage['power'])['power']
    minimum = min(mages, key=lambda mage: mage['power'])['power']
    average = round((sum(mage['power'] for mage in mages) / len(mages)), 2)
    return {'max_power': maximum, 'min_power': minimum, 'avg_power': average}


if __name__ == "__main__":
    artifacts = [{'name': "Crystal Orb", 'power': 85, 'type': "water"}]
    artifacts += [{'name': "Fire Staff", 'power': 92, 'type': "fire"}]
    print("")
    print("Testing artifact sorter...")
    sa = artifact_sorter(artifacts)
    fname = sa[0]['name']
    fpow = sa[0]['power']
    sname = sa[1]['name']
    spow = sa[1]['power']
    print(f"{fname} ({fpow} power) comes before {sname} ({spow} power)")
    print("")
    print("Testing spell transformer...")
    spells = ["fireball", "heal", "shield"]
    changed_spells = spell_transformer(spells)
    one = changed_spells[0]
    two = changed_spells[1]
    three = changed_spells[2]
    print(one, two, three)
