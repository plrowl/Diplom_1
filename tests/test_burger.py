from unittest.mock import Mock
from praktikum.burger import Burger
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


def test_burger_sets_bun_and_adds_ingredients():
    burger = Burger()
    bun = Bun("black bun", 100)
    ingredient = Ingredient(INGREDIENT_TYPE_SAUCE, "hot sauce", 50)

    burger.set_buns(bun)
    burger.add_ingredient(ingredient)

    assert burger.bun is bun
    assert burger.ingredients == [ingredient]


def test_burger_removes_ingredient_by_index():
    burger = Burger()
    burger.set_buns(Bun("white bun", 100))
    ing1 = Ingredient(INGREDIENT_TYPE_SAUCE, "hot", 10)
    ing2 = Ingredient(INGREDIENT_TYPE_FILLING, "cutlet", 30)

    burger.add_ingredient(ing1)
    burger.add_ingredient(ing2)

    burger.remove_ingredient(0)

    assert burger.ingredients == [ing2]


def test_burger_moves_ingredient():
    burger = Burger()
    burger.set_buns(Bun("white bun", 100))
    ing1 = Ingredient(INGREDIENT_TYPE_SAUCE, "hot", 10)
    ing2 = Ingredient(INGREDIENT_TYPE_FILLING, "cutlet", 30)
    ing3 = Ingredient(INGREDIENT_TYPE_SAUCE, "sour", 20)

    burger.add_ingredient(ing1)
    burger.add_ingredient(ing2)
    burger.add_ingredient(ing3)

    burger.move_ingredient(0, 2)

    assert burger.ingredients == [ing2, ing3, ing1]


def test_burger_price_uses_mocks():
    burger = Burger()

    mock_bun = Mock()
    mock_bun.get_price.return_value = 100
    burger.set_buns(mock_bun)

    mock_ing1 = Mock()
    mock_ing1.get_price.return_value = 30
    mock_ing2 = Mock()
    mock_ing2.get_price.return_value = 20

    burger.add_ingredient(mock_ing1)
    burger.add_ingredient(mock_ing2)

    assert burger.get_price() == 250

    mock_bun.get_price.assert_called()
    mock_ing1.get_price.assert_called()
    mock_ing2.get_price.assert_called()


def test_burger_receipt_format():
    burger = Burger()
    bun = Bun("red bun", 300)
    burger.set_buns(bun)

    ing1 = Ingredient(INGREDIENT_TYPE_SAUCE, "bbq", 100)
    ing2 = Ingredient(INGREDIENT_TYPE_FILLING, "cutlet", 200)
    burger.add_ingredient(ing1)
    burger.add_ingredient(ing2)

    receipt = burger.get_receipt()

    assert "(==== red bun ====)" in receipt
    assert "= sauce bbq =" in receipt
    assert "= filling cutlet =" in receipt
    assert receipt.strip().endswith("Price: 900")
