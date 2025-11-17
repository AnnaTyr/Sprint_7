import requests
import pytest
import allure
from time import sleep

from api_methods import *


class TestAcceptOrder:

    @pytest.mark.xfail(reason='Баг - code 404 и message Not found')
    @allure.title("Проверка принятия заказа курьером")
    def test_accept_order_existing_courier(self):
        credentials = register_new_courier_and_return_login_password()
        courier_id = login_courier(credentials)
        order_id = create_order()
        sleep(1)
        response = requests.put(
            f'https://qa-scooter.praktikum-services.ru/api/v1/orders/accept/{order_id}?courierId={courier_id}')
        assert response.status_code == 200
        assert response.json()['ok']

    @allure.title("Проверка принятия заказа без id курьера")
    def test_accept_order_without_courier_id(self):
        order_id = create_order()
        response = requests.put(
            f'https://qa-scooter.praktikum-services.ru/api/v1/orders/accept/{order_id}')
        assert response.status_code == 400
        assert response.json()['message'] == 'Недостаточно данных для поиска'

    @allure.title("Проверка принятия заказа без id заказа")
    def test_accept_order_without_order_id(self):
        credentials = register_new_courier_and_return_login_password()
        courier_id = login_courier(credentials)
        response = requests.put(
            f'https://qa-scooter.praktikum-services.ru/api/v1/orders/accept/courierId={courier_id}')
        assert response.status_code == 400
        assert response.json()['message'] == 'Недостаточно данных для поиска'

    @allure.title("Проверка принятия заказа незарегистрированным в системе курьером")
    def test_accept_order_not_existing_courier(self):
        credentials = register_new_courier_and_return_login_password()
        courier_id = login_courier(credentials)
        delete_courier(courier_id)
        order_id = create_order()
        response = requests.put(
            f'https://qa-scooter.praktikum-services.ru/api/v1/orders/accept/{order_id}?courierId={courier_id}')
        assert response.status_code == 404
        assert response.json()['message'] == 'Курьера с таким id не существует'

    @allure.title("Проверка принятия несуществующего заказа курьером")
    def test_accept_order_not_existing_courier(self):
        credentials = register_new_courier_and_return_login_password()
        courier_id = login_courier(credentials)
        order_id = 0
        response = requests.put(
            f'https://qa-scooter.praktikum-services.ru/api/v1/orders/accept/{order_id}?courierId={courier_id}')
        assert response.status_code == 404
        assert response.json()['message'] == 'Заказа с таким id не существует'

    @pytest.mark.xfail(reason='Баг - code 404 и message Not found')
    @allure.title("Проверка принятия заказа без id заказа и id курьера")
    def test_accept_order_without_required_params(self):
        response = requests.put(
            f'https://qa-scooter.praktikum-services.ru/api/v1/orders/accept')
        assert response.status_code == 400
        assert response.json()['message'] == 'Недостаточно данных для поиска'


