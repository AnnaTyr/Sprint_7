import requests
import allure
from helpers import generate_random_credentials, get_test_data_fields


@allure.step("Регистрация нового курьера")
def register_new_courier_and_return_login_password():

    # создаём список, чтобы метод мог его вернуть
    login_pass = []

    # генерируем логин, пароль и имя курьера
    login, password, first_name = generate_random_credentials()

    # собираем тело запроса
    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }

    # отправляем запрос на регистрацию курьера и сохраняем ответ в переменную response
    response = requests.post('https://qa-scooter.praktikum-services.ru/api/v1/courier', data=payload)

    # если регистрация прошла успешно (код ответа 201), добавляем в список логин и пароль курьера
    if response.status_code == 201:
        login_pass.append(login)
        login_pass.append(password)
        login_pass.append(first_name)

    # возвращаем список
    return login_pass


@allure.step("Авторизация курьером")
def login_courier(credentials):
    payload = {
        "login": credentials[0],
        "password": credentials[1]
    }
    response = requests.post('https://qa-scooter.praktikum-services.ru/api/v1/courier/login', data=payload)

    # возвращаем id курьера
    if response.status_code == 200:
        return response.json()["id"]


@allure.step("Удаление курьера")
def delete_courier(courier_id):
    response = requests.delete(f'https://qa-scooter.praktikum-services.ru/api/v1/courier/{courier_id}')

    # возвращаем id курьера
    if response.status_code != 200:
        raise Exception("Не удалось удалить курьера")


@allure.step("Создание заказа")
def create_order():
    name, last_name, address, station, phone, tomorrow_date, term, comment = get_test_data_fields()
    payload = {
        "firstName": name,
        "lastName": last_name,
        "address": address,
        "metroStation": station,
        "phone": phone,
        "rentTime": term,
        "deliveryDate": tomorrow_date,
        "comment": comment
    }
    response = requests.post('https://qa-scooter.praktikum-services.ru/api/v1/orders', json=payload)

    # возвращаем track заказа
    if response.status_code == 201:
        return response.json()["track"]
    else:
        raise Exception("Не удалось создать заказ")


@allure.step("Принятие заказа курьером")
def accept_order_by_courier(order_id, courier_id):
    response = requests.put(f'https://qa-scooter.praktikum-services.ru/api/v1/orders/accept/{order_id}?courierId={courier_id}')
    if response.status_code != 200:
        raise Exception("Не удалось принять заказ")
