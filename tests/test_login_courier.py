import requests
import allure
from helpers import generate_random_string
from urls import Urls
class TestLoginCourier:

    @allure.title('Проверка успешной авторизации существующего курьера')
    @allure.step('Проверяет успешную авторизацию существующего курьера (код ответа - 200 и id)')
    @allure.description('Генерируем нового курьера,регим его и пробуем залогиниться')
    def test_login_courier_and_id (self,register_new_courier):
       creation_courier,login_creation_courier = register_new_courier
       response = requests.post(f'{Urls.url_courier_create}', json=creation_courier)
       response = requests.post(f'{Urls.url_courier_login}', json=creation_courier)
       assert response.status_code == 200
       assert 'id' in response.json()

    @allure.title('Проверка получения ошибки авторизации при вводе несуществующего логина и пароля')
    @allure.step('Проверка получения ошибки авторизации при вводе несуществующего логина и пароля (код ответа - 404 и текст - "message": "Учетная запись не найдена")')
    @allure.description('Генерируем пароль и логин и пробуем залогиниться')
    def test_login_courier_fake (self):
       fake_data_login = {'login':generate_random_string(10), 'password':generate_random_string(10)}
       response = requests.post(f'{Urls.url_courier_login}', json=fake_data_login)
       assert response.status_code == 404
       assert response.json() == {"code": 404, "message": "Учетная запись не найдена"}


    @allure.title('Проверка получения ошибки авторизации при вводе существующего логина и пустого поля пароль')
    @allure.step('Проверяет получения ошибки авторизации при вводе существующего логина и пустого поля пароль (код ответа - 400 и текст - "message": "Недостаточно данных для входа")')
    @allure.description('Создаем курьера, изымаем только логин (пароль пустое поле) и пробуем залогиниться')
   
    def test_not_passw_data (self,register_new_courier):
       creation_courier,login_creation_courier = register_new_courier
       response = requests.post(f'{Urls.url_courier_create}', json=creation_courier)
       not_passw_data = {'login': login_creation_courier['login'], 'password': ''}
       response = requests.post(f'{Urls.url_courier_login}', json=not_passw_data)
       assert response.status_code == 400
       assert response.json() == {"code": 400, "message": "Недостаточно данных для входа"}

    @allure.title('Проверка получения ошибки авторизации при вводе существующего пароля и пустого поля логин')
    @allure.step('Проверяет получения ошибки авторизации при вводе существующего пароля и пустого поля логин (код ответа - 400 и текст - "message": "Недостаточно данных для входа")')
    @allure.description('Создаем курьера, изымаем только пароль (логин пустое поле) и пробуем залогиниться')
    def test_not_login_data (self,register_new_courier):
       creation_courier,login_creation_courier = register_new_courier
       response = requests.post(f'{Urls.url_courier_create}', json=creation_courier)
       not_login_data = {'login': '', 'password': login_creation_courier['password']}
       response = requests.post(f'{Urls.url_courier_login}', json=not_login_data)
       assert response.status_code == 400
       assert response.json() == {"code": 400, "message": "Недостаточно данных для входа"}

    @allure.title('Проверка получения ошибки авторизации при вводе существующего логина и фейкового пароля')
    @allure.step('Проверяет получения ошибки авторизации при вводе существующего логина и фейкового пароля (код ответа - 404 и текст - "message": "Учетная запись не найдена")')
    @allure.description('Создаем курьера, изымаем только логин генерируем пароль и пробуем залогиниться')
   
    def test_fake_passw_data (self,register_new_courier):
       creation_courier,login_creation_courier = register_new_courier
       response = requests.post(f'{Urls.url_courier_create}', json=creation_courier)
       fake_passw_data = {'login': login_creation_courier['login'], 'password': generate_random_string(10) }
       response = requests.post(f'{Urls.url_courier_login}', json=fake_passw_data)
       assert response.status_code == 404
       assert response.json() == {"code": 404, "message": "Учетная запись не найдена"}

    @allure.title('Проверка получения ошибки авторизации при вводе существующего пароля и фейкового логина')
    @allure.step('Проверяет получения ошибки авторизации при вводе существующего пароля и фейкового логина (код ответа - 404 и текст - "message": "Учетная запись не найдена")')
    @allure.description('Создаем курьера, изымаем только пароль генерируем логин и пробуем залогиниться')
   
    def test_fake_login_data (self,register_new_courier):
       creation_courier,login_creation_courier = register_new_courier
       response = requests.post(f'{Urls.url_courier_create}', json=creation_courier)
       fake_login_data = {'login': generate_random_string(10), 'password': login_creation_courier['password']}
       response = requests.post(f'{Urls.url_courier_login}', json=fake_login_data)
       assert response.status_code == 404
       assert response.json() == {"code": 404, "message": "Учетная запись не найдена"}