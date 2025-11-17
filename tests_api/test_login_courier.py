import requests
import pytest
import allure

from api_methods import *
from helpers import generate_random_credentials


@pytest.fixture(scope='function')
def setup_method():
    credentials = register_new_courier_and_return_login_password()

    yield credentials

    courier_id = login_courier(credentials)
    delete_courier(courier_id)


class TestLoginCourier:

    @allure.title("Проверка логина курьера с валидными кредами")
    def test_login_existing_courier(self, setup_method):
        credentials = setup_method
        payload = {
            "login": credentials[0],
            "password": credentials[1]
        }
        response = requests.post('https://qa-scooter.praktikum-services.ru/api/v1/courier/login', data=payload)
        assert response.status_code == 200
        assert 'id' in response.json()

    @allure.title("Проверка логина курьера с невалидным паролем")
    def test_login_invalid_password(self, setup_method):
        credentials = setup_method
        payload = {
            "login": credentials[0],
            "password": 'password'
        }
        response = requests.post('https://qa-scooter.praktikum-services.ru/api/v1/courier/login', data=payload)
        assert response.status_code == 404
        assert response.json()['message'] == 'Учетная запись не найдена'

    @allure.title("Проверка логина незарегистрированным в системе курьером")
    def test_login_not_existing_courier(self):
        login, password, _ = generate_random_credentials()
        payload = {
            "login": login,
            "password": password
        }
        response = requests.post('https://qa-scooter.praktikum-services.ru/api/v1/courier/login', data=payload)
        assert response.status_code == 404
        assert response.json()['message'] == 'Учетная запись не найдена'

    @allure.title("Проверка логина без обязательного поля")
    @pytest.mark.parametrize("required_field", [
        "login",
        pytest.param("password", marks=pytest.mark.xfail(reason="Баг - запрос без пароля падает по таймауту"))
    ])
    def test_login_without_required_field(self, setup_method, required_field):
        credentials = setup_method
        if required_field == 'login':
            payload = {
                "password": credentials[1]
            }
        else:
            payload = {
                "login": credentials[0],
            }

        response = requests.post('https://qa-scooter.praktikum-services.ru/api/v1/courier/login', data=payload, timeout=3)
        assert response.status_code == 400
        assert response.json()['message'] == 'Недостаточно данных для входа'
