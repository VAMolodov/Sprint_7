import requests
import pytest
from urls import Urls
from helpers import generate_random_string


@pytest.fixture
def register_new_courier():
    
    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)

    creation_courier = {'login': login,'password': password,'firstName': first_name}
    login_creation_courier = {'login': login,'password': password}

    yield creation_courier,login_creation_courier

    login_response = requests.post(f'{Urls.url_courier_login}', json=login_creation_courier) 
    requests.delete(f'{Urls.url_courier_login}{login_response.json()["id"]}')