import allure
import pytest
from praktikum.ingredient import Ingredient


class TestIngredient:
    
    @allure.title('Проверка, что конструктор правильно устанавливает все атрибуты')
    def test_init_sets_correct_attributes(self):
        ingredient = Ingredient("SAUCE", "ketchup", 50.0)
        
        assert ingredient.type == "SAUCE"
        assert ingredient.name == "ketchup"
        assert ingredient.price == 50.0

    @allure.title('Проверка, что get_price возвращает правильную цену')
    def test_get_price_returns_correct_value(self):
        ingredient = Ingredient("FILLING", "beef", 200.0)
        
        price = ingredient.get_price()
        assert price == 200.0
        assert isinstance(price, float)

    @allure.title('Проверка, что get_price возвращает 0 для ингредиента с нулевой ценой')
    def test_get_price_returns_zero(self):
        ingredient = Ingredient("SAUCE", "water", 0.0)
        
        price = ingredient.get_price()
        assert price == 0.0

    @allure.title('Проверка, что get_price всегда возвращает float')
    def test_get_price_returns_float(self):
        ingredient = Ingredient("FILLING", "chicken", 150.0)
        
        price = ingredient.get_price()
        assert isinstance(price, float)

    @allure.title('Проверка, что get_name возвращает правильное имя')
    def test_get_name_returns_correct_value(self):
        ingredient = Ingredient("SAUCE", "mayonnaise", 30.0)
        
        name = ingredient.get_name()
        assert name == "mayonnaise"
        assert isinstance(name, str)

    @allure.title('Проверка, что get_name работает с пустой строкой')
    def test_get_name_with_empty_string(self):
        ingredient = Ingredient("FILLING", "", 10.0)
        
        name = ingredient.get_name()
        assert name == ""
        assert isinstance(name, str)

    @allure.title('Проверка, что get_name работает с длинными именами')
    def test_get_name_with_long_name(self):
        long_name = "very long ingredient name with spaces"
        ingredient = Ingredient("SAUCE", long_name, 100.0)
        
        name = ingredient.get_name()
        assert name == long_name

    @allure.title('Проверка, что get_type возвращает правильный тип')
    def test_get_type_returns_correct_value(self):
        ingredient = Ingredient("FILLING", "fish", 180.0)
        
        ingredient_type = ingredient.get_type()
        assert ingredient_type == "FILLING"
        assert isinstance(ingredient_type, str)

    @allure.title('Параметризованный тест для проверки всех методов с разными данными')
    @pytest.mark.parametrize("ingredient_type, name, price", [
        ("11111", "11111", 50.0),
        ("", "", 200.0),
        ("!!!!!!", "@@@@@@", 0.0),
        ("0000000", "@@@@@@", 90.0),
        ("SAUCE123@@@", "fish123@@@", -60.1),
    ])
    def test_all_methods_with_different_ingredients(self, ingredient_type, name, price):
        ingredient = Ingredient(ingredient_type, name, price)
        
        assert ingredient.get_type() == ingredient_type
        assert ingredient.get_name() == name
        assert ingredient.get_price() == price

    @allure.title('Проверка работы с отрицательной ценой')
    def test_negative_price(self):
        ingredient = Ingredient("SAUCE", "discount_sauce", -1.0)
        
        price = ingredient.get_price()
        assert price == -1.0

    @allure.title('Проверка работы с очень высокой ценой')
    def test_very_high_price(self):
        ingredient = Ingredient("FILLING", "caviar", 9999999.99999999)
        
        price = ingredient.get_price()
        assert price == 9999999.99999999
