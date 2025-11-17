import pytest
import requests
import allure

from api_methods import *
from helpers import OrderModel


class TestGetOrderList:

    @pytest.mark.xfail(reason='Баг - ошибка 404 при принятии заказа курьером')
    @allure.title("Проверка получения списка заказов курьера")
    def test_get_order_list_by_courier_id(self):
        credentials = register_new_courier_and_return_login_password()
        courier_id = login_courier(credentials)
        order_id = create_order()
        order_2_id = create_order()
        accept_order_by_courier(courier_id, order_id)
        response = requests.get(f'https://qa-scooter.praktikum-services.ru/api/v1/orders?{courier_id}')
        assert order_id in response.json()["orders"]["id"]
        assert order_2_id not in response.json()["orders"]["id"]

    @pytest.mark.xfail(reason="Баг - обязательные поля могут быть None")
    @allure.title("Проверка получения списка всех заказов")
    def test_get_order_list_all(self):
        response = requests.get('https://qa-scooter.praktikum-services.ru/api/v1/orders')
        orders = response.json()['orders']
        try:
            [OrderModel.model_validate(order) for order in orders]
        except ValueError as e:
            raise AssertionError(f"Структура ответа не соответствует ожидаемой: ошибка {str(e)}")

    @pytest.mark.xfail(reason='Баг - список заказов возвращается для удаленного курьера')
    @allure.title("Проверка получения списка заказов незарегистрированного в системе курьера")
    def test_get_order_list_by_not_existing_courier_id(self):
        credentials = register_new_courier_and_return_login_password()
        courier_id = login_courier(credentials)
        delete_courier(courier_id)
        response = requests.get(f'https://qa-scooter.praktikum-services.ru/api/v1/orders?{courier_id}')
        assert response.status_code == 404
        assert response.json()["message"] == f'Курьер с идентификатором {courier_id} не найден'
