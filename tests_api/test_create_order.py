import requests
import pytest
import allure

from helpers import get_test_data_fields


class TestCreateOrder:

    @pytest.mark.parametrize("color", (["BLACK"], ["GREY"], ["BLACK", "GREY"], []))
    @allure.title("Проверка создания заказа")
    def test_create_order_select_color(self, color):
        name, last_name, address, station, phone, tomorrow_date, term, comment = get_test_data_fields()
        payload = {
            "firstName": name,
            "lastName": last_name,
            "address": address,
            "metroStation": station,
            "phone": phone,
            "rentTime": term,
            "deliveryDate": tomorrow_date,
            "comment": comment,
            "color": color
        }
        response = requests.post('https://qa-scooter.praktikum-services.ru/api/v1/orders', json=payload)
        assert response.status_code == 201
        assert 'track' in response.json()
