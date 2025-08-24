import requests
import allure
from urls import Urls

class TestListOrder:

    @allure.title('Проверка получения списка заказов')
    @allure.step('Проверяет получение списка заказов (код ответа - 200 и "orders" в ответе)')

    def test_get_list_of_order(self):
        response = requests.get(f'{Urls.url_list_of_orders}')
        assert response.status_code == 200
        assert 'orders' in response.json()