from .light_spellbook import light_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> str:
    allowed = light_spell_allowed_ingredients()
    ingredients_list: list = []
    current = ""
    for c in ingredients:
        if c != " " and c != "" and c != ',':
            current += c
        else:
            ingredients_list.append(current)
            current = ""
    ingredients_list.append(current)
    i = 0
    while i < len(ingredients_list):
        if ingredients_list[i].lower() in allowed:
            return f"{ingredients} - VALID"
        i += 1
    return f"{ingredients} - INVALID"
