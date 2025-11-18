import random

import requests
import pytest
import allure

from api_methods import *
from data import ERROR_MESSAGE
from urls import COURIER_URL_V1


class TestDeleteCourier:

    @allure.title("Проверка удаления существующего в системе курьера")
    def test_delete_existing_courier(self):
        credentials = register_new_courier_and_return_login_password()
        courier_id = login_courier(credentials)
        response = requests.delete(f'{COURIER_URL_V1}/{courier_id}')
        assert response.status_code == 200
        assert response.json()['ok']

    @allure.title("Проверка удаления курьера c несуществующим id")
    def test_delete_not_existing_courier(self):
        credentials = register_new_courier_and_return_login_password()
        courier_id = login_courier(credentials)
        delete_courier(courier_id)
        response = requests.delete(f'{COURIER_URL_V1}/{courier_id}')
        assert response.status_code == 404
        assert response.json()['message'] == ERROR_MESSAGE['not_existing_courier_id_delete']

    @pytest.mark.xfail(reason='Баг - code 404 и message Not found')
    @allure.title("Проверка удаления курьера без id")
    def test_delete_courier_without_id(self):
        response = requests.delete(f'{COURIER_URL_V1}')
        assert response.status_code == 400
        assert response.json()['message'] == ERROR_MESSAGE['required_field_delete_courier']
