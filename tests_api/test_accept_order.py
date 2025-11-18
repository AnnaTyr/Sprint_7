import requests
import pytest
import allure

from api_methods import *
from data import ERROR_MESSAGE
from urls import ORDERS_ACCEPT_URL_V1


class TestAcceptOrder:

    @pytest.mark.xfail(reason='Баг - code 404 и message Not found')
    @allure.title("Проверка принятия заказа курьером")
    def test_accept_order_existing_courier(self, new_courier_with_id):
        courier_id = new_courier_with_id
        order_id = create_order()
        response = requests.put(f'{ORDERS_ACCEPT_URL_V1}/{order_id}?courierId={courier_id}')
        assert response.status_code == 200
        assert response.json()['ok']

    @allure.title("Проверка принятия заказа без id курьера")
    def test_accept_order_without_courier_id(self):
        order_id = create_order()
        response = requests.put(f'{ORDERS_ACCEPT_URL_V1}/{order_id}')
        assert response.status_code == 400
        assert response.json()['message'] == ERROR_MESSAGE['required_param_accept_order']

    @allure.title("Проверка принятия заказа без id заказа")
    def test_accept_order_without_order_id(self, new_courier_with_id):
        courier_id = new_courier_with_id
        response = requests.put(f'{ORDERS_ACCEPT_URL_V1}/courierId={courier_id}')
        assert response.status_code == 400
        assert response.json()['message'] == ERROR_MESSAGE['required_param_accept_order']

    @allure.title("Проверка принятия заказа незарегистрированным в системе курьером")
    def test_accept_order_not_existing_courier(self, new_courier_with_id):
        delete_courier(new_courier_with_id)
        order_id = create_order()
        response = requests.put(f'{ORDERS_ACCEPT_URL_V1}/{order_id}?courierId={new_courier_with_id}')
        assert response.status_code == 404
        assert response.json()['message'] == ERROR_MESSAGE['not_existing_courier_id']

    @allure.title("Проверка принятия несуществующего заказа курьером")
    def test_accept_order_not_existing_courier(self, new_courier_with_id):
        courier_id = new_courier_with_id
        order_id = 0
        response = requests.put(f'{ORDERS_ACCEPT_URL_V1}/{order_id}?courierId={courier_id}')
        assert response.status_code == 404
        assert response.json()['message'] == ERROR_MESSAGE['not_existing_order_id']

    @pytest.mark.xfail(reason='Баг - code 404 и message Not found')
    @allure.title("Проверка принятия заказа без id заказа и id курьера")
    def test_accept_order_without_required_params(self):
        response = requests.put(f'{ORDERS_ACCEPT_URL_V1}')
        assert response.status_code == 400
        assert response.json()['message'] == ERROR_MESSAGE['required_param_accept_order']


