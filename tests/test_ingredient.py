import pytest
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


@pytest.mark.parametrize(
    "ing_type, name, price",
    [
        (INGREDIENT_TYPE_SAUCE, "hot sauce", 100),
        (INGREDIENT_TYPE_SAUCE, "bbq", 150.5),
        (INGREDIENT_TYPE_FILLING, "cutlet", 200),
    ],
)
def test_ingredient_creates_and_returns_fields(ing_type, name, price):
    ingredient = Ingredient(ing_type, name, price)

    assert ingredient.get_type() == ing_type
    assert ingredient.get_name() == name
    assert ingredient.get_price() == price
