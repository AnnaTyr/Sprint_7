import random

import requests
import pytest
import allure

from api_methods import *


class TestDeleteCourier:

    @allure.title("Проверка удаления существующего в системе курьера")
    def test_delete_existing_courier(self):
        credentials = register_new_courier_and_return_login_password()
        courier_id = login_courier(credentials)
        response = requests.delete(f'https://qa-scooter.praktikum-services.ru/api/v1/courier/{courier_id}')
        assert response.status_code == 200
        assert response.json()['ok']

    @allure.title("Проверка удаления курьера c несуществующим id")
    def test_delete_not_existing_courier(self):
        credentials = register_new_courier_and_return_login_password()
        courier_id = login_courier(credentials)
        delete_courier(courier_id)
        response = requests.delete(f'https://qa-scooter.praktikum-services.ru/api/v1/courier/{courier_id}')
        assert response.status_code == 404
        assert response.json()['message'] == 'Курьера с таким id нет.'

    @pytest.mark.xfail(reason='Баг - code 404 и message Not found')
    @allure.title("Проверка удаления курьера без id")
    def test_delete_courier_without_id(self):
        response = requests.delete(f'https://qa-scooter.praktikum-services.ru/api/v1/courier/')
        assert response.status_code == 400
        assert response.json()['message'] == 'Недостаточно данных для удаления курьера'
