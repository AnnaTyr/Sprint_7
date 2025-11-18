BASE_URL = "https://qa-scooter.praktikum-services.ru"
API_VERSION = {
    "v1": "/api/v1"
}
API_COURIER = {
    "courier": "/courier",
    "courier_login": "/courier/login"
}
API_ORDERS = {
    "orders": "/orders",
    "orders_accept": "/orders/accept",

}
COURIER_URL_V1 = f'{BASE_URL}{API_VERSION["v1"]}{API_COURIER["courier"]}'
COURIER_LOGIN_URL_V1 = f'{BASE_URL}{API_VERSION["v1"]}{API_COURIER["courier_login"]}'
ORDERS_URL_V1 = f'{BASE_URL}{API_VERSION["v1"]}{API_ORDERS["orders"]}'
ORDERS_ACCEPT_URL_V1 = f'{BASE_URL}{API_VERSION["v1"]}{API_ORDERS["orders_accept"]}'
