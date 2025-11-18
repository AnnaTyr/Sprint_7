import requests
import pytest
import allure

from helpers import generate_random_credentials
from api_methods import *
from data import ERROR_MESSAGE
from urls import COURIER_URL_V1


class TestCourierCreateApi:

    @allure.title("Проверка создания курьера с обязательными полями")
    def test_create_courier_required_fields(self, teardown_method):
        login, password, _ = generate_random_credentials()
        payload = {
            "login": login,
            "password": password
        }
        response = requests.post(f'{COURIER_URL_V1}', data=payload)
        assert response.status_code == 201
        assert response.json()['ok']
        teardown_method.append((login, password))

    @allure.title("Проверка создания курьера с обязательными и необязательными полями")
    def test_create_courier_required_and_additional_fields(self, teardown_method):
        login, password, first_name = generate_random_credentials()
        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }
        response = requests.post(f'{COURIER_URL_V1}', data=payload)
        assert response.status_code == 201
        assert response.json()['ok']
        teardown_method.append((login, password))

    @allure.title("Проверка создания курьера без обязательного поля login")
    def test_create_without_required_field(self, new_courier):
        credentials = new_courier
        payload = {
            "password": credentials[1],
            "firstName": credentials[2]
        }

        response = requests.post(f'{COURIER_URL_V1}', data=payload)
        assert response.status_code == 400
        assert response.json()["message"] == ERROR_MESSAGE['required_field_create_courier']

    @allure.title("Проверка создания курьера без обязательного поля password")
    def test_create_without_required_field(self, new_courier):
        credentials = new_courier
        payload = {
            "login": credentials[0],
            "firstName": credentials[2]
            }
        response = requests.post(f'{COURIER_URL_V1}', data=payload)
        assert response.status_code == 400
        assert response.json()["message"] == ERROR_MESSAGE['required_field_create_courier']

    @allure.title("Проверка создания дубликата курьера")
    def test_create_existing_courier(self, new_courier):
        credentials = new_courier
        payload = {
            "login": credentials[0],
            "password": credentials[1],
            "firstName": credentials[2]
        }
        response = requests.post(f'{COURIER_URL_V1}', data=payload)
        assert response.status_code == 409
        assert response.json()["message"] == ERROR_MESSAGE['existing_login']

    @allure.title("Проверка создания курьера с уже существующим в системе логином")
    def test_create_existing_login(self, new_courier):
        login, valid_password, _ = new_courier
        _, password, first_name = generate_random_credentials()
        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }
        response = requests.post(f'{COURIER_URL_V1}', data=payload)
        assert response.status_code == 409
        assert response.json()["message"] == ERROR_MESSAGE['existing_login']
