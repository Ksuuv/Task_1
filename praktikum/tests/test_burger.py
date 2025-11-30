import allure
from unittest.mock import Mock
from praktikum.burger import Burger
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient


class TestBurger:

    @allure.title('Проверка, что конструктор создает пустой бургер')
    def test_init_creates_empty_burger(self):
        burger = Burger()
        
        assert burger.bun is None
        assert burger.ingredients == []
        assert len(burger.ingredients) == 0

    @allure.title('Тест установки булочки')
    def test_set_buns(self):
        burger = Burger()
        mock_bun = Mock()
        
        burger.set_buns(mock_bun)
        assert burger.bun == mock_bun

    @allure.title('Тест на добавление ингредиента')
    def test_add_ingredient(self):
        burger = Burger()
        mock_ingredient = Mock()
        
        burger.add_ingredient(mock_ingredient)
        assert len(burger.ingredients) == 1
        assert burger.ingredients[0] == mock_ingredient

    @allure.title('Тест на удаление ингредиента')
    def test_remove_ingredient(self):
        burger = Burger()
        ingredient1 = Ingredient("SAUCE", "ketchup", 50.0)
        ingredient2 = Ingredient("FILLING", "cheese", 80.0)
        burger.ingredients = [ingredient1, ingredient2]
        
        burger.remove_ingredient(0)
        assert len(burger.ingredients) == 1
        assert burger.ingredients[0] == ingredient2

    @allure.title('Тест на перемещение ингредиента')
    def test_move_ingredient(self):
        burger = Burger()
        ingredient1 = Ingredient("SAUCE", "ketchup", 50.0)
        ingredient2 = Ingredient("FILLING", "cheese", 80.0)
        ingredient3 = Ingredient("FILLING", "beef", 100.0)
        burger.ingredients = [ingredient1, ingredient2, ingredient3]
        
        burger.move_ingredient(0, 2)
        assert burger.ingredients == [ingredient2, ingredient3, ingredient1]

    @allure.title('Тест на расчет цены')
    def test_get_price(self):
        burger = Burger()
        bun = Bun("white bun", 100.0)
        ingredient = Ingredient("SAUCE", "ketchup", 50.0)
        
        burger.set_buns(bun)
        burger.add_ingredient(ingredient)
        price = burger.get_price()
        assert price == 250.0

    @allure.title('Тест на формирование чека')
    def test_get_receipt(self):
        burger = Burger()
        
        mock_bun = Mock()
        mock_bun.get_name.return_value = "white bun"
        mock_bun.get_price.return_value = 100.0
        
        mock_ingredient = Mock()
        mock_ingredient.get_type.return_value = "SAUCE"
        mock_ingredient.get_name.return_value = "ketchup"
        mock_ingredient.get_price.return_value = 50.0
        
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)
        receipt = burger.get_receipt()
        assert "(==== white bun ====)" in receipt
        assert "= sauce ketchup =" in receipt
        assert "Price: 250.0" in receipt
