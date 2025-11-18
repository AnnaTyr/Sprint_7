import pytest

from api_methods import *


@pytest.fixture(scope='function')
def new_courier():
    credentials = register_new_courier_and_return_login_password()

    yield credentials

    courier_id = login_courier(credentials)
    delete_courier(courier_id)


@pytest.fixture(scope='function')
def new_courier_with_id():
    credentials = register_new_courier_and_return_login_password()
    courier_id = login_courier(credentials)

    yield courier_id

    delete_courier(courier_id)


@pytest.fixture(scope='function')
def teardown_method():
    couriers = []

    yield couriers
    for courier in couriers:
        courier_id = login_courier(courier)
        delete_courier(courier_id)
