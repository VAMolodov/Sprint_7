import requests
import allure
import pytest
from helpers import generate_random_string
from urls import Urls


class TestCreateCourier:

    @allure.title('Проверка успешного создание сгененрированного курьера')
    @allure.step('Проверяет успешное создания курьера (код ответа - 201 и текст - "ok": True)')
    def test_create_new_courier(self,register_new_courier):
       creation_courier, login_creation_courier = register_new_courier
       response = requests.post(f'{Urls.url_courier_create}', json=creation_courier)
       assert response.status_code == 201
       assert response.json() == {"ok": True}

    @allure.title('Проверка появления ошибки при создании курьера с существующим логином')
    @allure.step('Проверяет что нельзя создать курьера с существующим логином (код - 409 и текст - "message": "Этот логин уже используется")')  
    def test_create_courier_existing_login (self, register_new_courier):
      creation_courier,login_creation_courier = register_new_courier 
      response = requests.post(f'{Urls.url_courier_create}', json=creation_courier) 
      response = requests.post(f'{Urls.url_courier_create}', json=login_creation_courier)
      assert response.status_code == 409
      assert response.json() == {"code": 409, "message": "Этот логин уже используется. Попробуйте другой."}

    @allure.title('Проверка появления ошибки при создании курьера с незаполненными обязательными полями')
    @allure.step('Проверяет что нельзя создать курьера с пустыми полями логин или пароль (код - 400 и текст - "message": "Недостаточно данных для создания учетной записи")')  
    @pytest.mark.parametrize('empty_data',
                            [{'login': '', 'password': generate_random_string(10)},
                            {'login': generate_random_string(10), 'password': ''}])
    def test_create_courier_without_login_or_pass (self, empty_data):
    
      response = requests.post(f'{Urls.url_courier_create}', data=empty_data) 
      assert response.status_code == 400
      assert response.json() == {"code": 400, "message": "Недостаточно данных для создания учетной записи"} 