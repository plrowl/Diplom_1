from praktikum.database import Database
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING

def test_database_returns_default_buns():
    db = Database()
    buns = db.available_buns()
    assert len(buns) == 3
    assert buns[0].get_name() == "black bun"
    assert buns[1].get_name() == "white bun"
    assert buns[2].get_name() == "red bun"


def test_database_returns_default_ingredients():
    db = Database()

    ingredients = db.available_ingredients()
    assert len(ingredients) == 6
    sauces = [i for i in ingredients if i.get_type() == INGREDIENT_TYPE_SAUCE]
    fillings = [i for i in ingredients if i.get_type() == INGREDIENT_TYPE_FILLING]
    assert len(sauces) == 3
    assert len(fillings) == 3
