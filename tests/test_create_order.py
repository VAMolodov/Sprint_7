import requests
import allure
import pytest
from urls import Urls
from data import DataOrder

class TestCreateOrder:

    
    @allure.title('Проверка создания заказа с разными цветами и без него')
    @allure.description('Сделана параметризация одного параметра "color", т.к по заданию только он требует проверки ')
    @allure.step('Проверка создания заказа с разными цветами и без него (код ответа - 201 и "track" в ответе)')

    @pytest.mark.parametrize('color', [['BLACK'],['GREY'],['BLACK', 'GRAY'],[]])

    def test_create_order(self, color):
        payload_color = DataOrder.data_order.copy()
        payload_color['color'] = color
        response = requests.post(f'{Urls.url_orders_create}', json=payload_color)
        assert response.status_code == 201
        assert 'track' in response.json()