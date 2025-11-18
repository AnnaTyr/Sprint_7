import pytest
import requests
import allure

from api_methods import *
from helpers import is_valid_response
from urls import ORDERS_URL_V1


class TestGetOrderList:

    @pytest.mark.xfail(reason='Баг - ошибка 404 при принятии заказа курьером')
    @allure.title("Проверка получения списка заказов курьера")
    def test_get_order_list_by_courier_id(self, new_courier_with_id):
        courier_id = new_courier_with_id
        order_id = create_order()
        order_2_id = create_order()
        accept_order_by_courier(courier_id, order_id)
        response = requests.get(f'{ORDERS_URL_V1}?{courier_id}')
        assert order_id in response.json()["orders"]["id"]
        assert order_2_id not in response.json()["orders"]["id"]

    @pytest.mark.xfail(reason="Баг - обязательные поля могут быть None")
    @allure.title("Проверка получения списка всех заказов")
    def test_get_order_list_all(self):
        response = requests.get(f'{ORDERS_URL_V1}')
        orders = response.json()['orders']
        assert is_valid_response(orders)

    @pytest.mark.xfail(reason='Баг - список заказов возвращается для удаленного курьера')
    @allure.title("Проверка получения списка заказов незарегистрированного в системе курьера")
    def test_get_order_list_by_not_existing_courier_id(self):
        credentials = register_new_courier_and_return_login_password()
        courier_id = login_courier(credentials)
        delete_courier(courier_id)
        response = requests.get(f'{ORDERS_URL_V1}?{courier_id}')
        assert response.status_code == 404
        assert response.json()["message"] == f'Курьер с идентификатором {courier_id} не найден'
