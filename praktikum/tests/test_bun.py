import allure
import pytest
from praktikum.bun import Bun

class TestBun:
    
    @allure.title('Тест создания булочки с правильными параметрами')
    def test_bun_creation(self):
        bun = Bun("Краторная булка", 100.50)
        
        assert bun.name == "Краторная булка"
        assert bun.price == 100.50
    
    @allure.title('Тест метода get_name')
    def test_get_name(self):
        bun = Bun("Сахарная булочка", 85.0)
        
        assert bun.get_name() == "Сахарная булочка"
    
    @allure.title('Тест метода get_price')
    def test_get_price(self):
        bun = Bun("Тёмная булочка", 120.75)
        
        assert bun.get_price() == 120.75
    
    @allure.title('Тест создания булочки с нулевой ценой')
    def test_price_zero(self):
        bun = Bun("Бесплатная булочка", 0.0)
        
        assert bun.get_price() == 0.0
    
    @allure.title('Тест создания булочки с именем из специальных символов')
    def test_special_characters_name(self):
        bun = Bun("Булка!!!", 50.0)
        
        assert bun.get_name() == "Булка!!!"
    
    @allure.title('Параметризованный тест с разными наборами данных')
    @pytest.mark.parametrize("name, price", [
        ("@@@@@", 1),
        ("11111", -1),
        ("     ", 99999999.9999999999999),
        ("", 0),
    ])
    def test_bun_with_different_parameters(self, name, price):
        bun = Bun(name, price)
        
        assert bun.get_name() == name
        assert bun.get_price() == price