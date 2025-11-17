import requests
import pytest
import allure

from helpers import generate_random_credentials
from api_methods import *


@pytest.fixture(scope='function')
def teardown_method():
    couriers = []

    yield couriers
    for courier in couriers:
        courier_id = login_courier(courier)
        delete_courier(courier_id)


class TestCourierCreateApi:

    @allure.title("Проверка создания курьера с обязательными полями")
    def test_create_courier_required_fields(self, teardown_method):
        login, password, _ = generate_random_credentials()
        payload = {
            "login": login,
            "password": password
        }
        response = requests.post('https://qa-scooter.praktikum-services.ru/api/v1/courier', data=payload)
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
        response = requests.post('https://qa-scooter.praktikum-services.ru/api/v1/courier', data=payload)
        assert response.status_code == 201
        assert response.json()['ok']
        teardown_method.append((login, password))

    @allure.title("Проверка создания курьера без обязательного поля")
    @pytest.mark.parametrize("required_field", ["login", "password"])
    def test_create_without_required_field(self, teardown_method, required_field):
        credentials = register_new_courier_and_return_login_password()
        if required_field == 'login':
            payload = {
                "password": credentials[1],
                "firstName": credentials[2]
            }
        else:
            payload = {
                "login": credentials[0],
                "firstName": credentials[2]
            }
        response = requests.post('https://qa-scooter.praktikum-services.ru/api/v1/courier', data=payload)
        assert response.status_code == 400
        assert response.json()["message"] == 'Недостаточно данных для создания учетной записи'
        teardown_method.append((credentials[0], credentials[1]))

    @allure.title("Проверка создания дубликата курьера")
    def test_create_existing_courier(self, teardown_method):
        credentials = register_new_courier_and_return_login_password()
        payload = {
            "login": credentials[0],
            "password": credentials[1],
            "firstName": credentials[2]
        }
        response = requests.post('https://qa-scooter.praktikum-services.ru/api/v1/courier', data=payload)
        assert response.status_code == 409
        assert response.json()["message"] == 'Этот логин уже используется. Попробуйте другой.'
        teardown_method.append((credentials[0], credentials[1]))

    @allure.title("Проверка создания курьера с уже существующим в системе логином")
    def test_create_existing_login(self, teardown_method):
        login, valid_password, _ = register_new_courier_and_return_login_password()
        _, password, first_name = generate_random_credentials()
        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }
        response = requests.post('https://qa-scooter.praktikum-services.ru/api/v1/courier', data=payload)
        assert response.status_code == 409
        assert response.json()["message"] == 'Этот логин уже используется. Попробуйте другой.'
        teardown_method.append((login, valid_password))
