import requests
import pytest
import allure

from api_methods import *
from helpers import generate_random_credentials
from data import ERROR_MESSAGE
from urls import COURIER_LOGIN_URL_V1


class TestLoginCourier:

    @allure.title("Проверка логина курьера с валидными кредами")
    def test_login_existing_courier(self, new_courier):
        credentials = new_courier
        payload = {
            "login": credentials[0],
            "password": credentials[1]
        }
        response = requests.post(f'{COURIER_LOGIN_URL_V1}', data=payload)
        assert response.status_code == 200
        assert 'id' in response.json()

    @allure.title("Проверка логина курьера с невалидным паролем")
    def test_login_invalid_password(self, new_courier):
        credentials = new_courier
        payload = {
            "login": credentials[0],
            "password": 'password'
        }
        response = requests.post(f'{COURIER_LOGIN_URL_V1}', data=payload)
        assert response.status_code == 404
        assert response.json()['message'] == ERROR_MESSAGE['no_account']

    @allure.title("Проверка логина незарегистрированным в системе курьером")
    def test_login_not_existing_courier(self):
        login, password, _ = generate_random_credentials()
        payload = {
            "login": login,
            "password": password
        }
        response = requests.post(f'{COURIER_LOGIN_URL_V1}', data=payload)
        assert response.status_code == 404
        assert response.json()['message'] == ERROR_MESSAGE['no_account']

    @allure.title("Проверка логина без обязательного поля login")
    def test_login_without_login(self, new_courier):
        credentials = new_courier
        payload = {
            "password": credentials[1]
        }

        response = requests.post(f'{COURIER_LOGIN_URL_V1}', data=payload, timeout=3)
        assert response.status_code == 400
        assert response.json()['message'] == ERROR_MESSAGE['required_field_login']

    @pytest.mark.xfail(reason='Баг - без password падаем по таймауту')
    @allure.title("Проверка логина без обязательного поля password")
    def test_login_without_required_field(self, new_courier):
        credentials = new_courier
        payload = {
            "login": credentials[0],
        }

        response = requests.post(f'{COURIER_LOGIN_URL_V1}', data=payload, timeout=3)
        assert response.status_code == 400
        assert response.json()['message'] == ERROR_MESSAGE['required_field_login']
