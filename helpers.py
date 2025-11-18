import random
import string
from typing import Optional, List
from pydantic import BaseModel
from faker import Faker
from datetime import date, timedelta
import random


# метод генерирует строку, состоящую только из букв нижнего регистра, в качестве параметра передаём длину строки
def generate_random_string(length):
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for i in range(length))
    return random_string

def generate_random_credentials():
    # генерируем логин, пароль и имя курьера
    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)
    return login, password, first_name


def get_test_data_fields():
    fake = Faker('ru_RU')
    name = fake.first_name()
    last_name = fake.last_name()
    address = fake.city()
    station = random.randint(1, 10)
    phone = fake.msisdn()
    tomorrow = date.today() + timedelta(days=1)
    tomorrow_date = tomorrow.strftime("%Y-%m-%d")
    term = random.randint(1, 7)
    comment = generate_random_string(10)
    return name, last_name, address, station, phone, tomorrow_date, term, comment


def is_valid_response(orders):
    try:
        [OrderModel.model_validate(order) for order in orders]
        return True
    except ValueError as e:
        raise AssertionError(f"Структура ответа не соответствует ожидаемой: ошибка {str(e)}")


class OrderModel(BaseModel):
    id: int
    courierId: Optional[int]
    firstName: str
    lastName: str
    address: str
    metroStation: str
    phone: str
    rentTime: int
    deliveryDate: str
    track: int
    color: Optional[List[str]]
    comment: Optional[str]
    createdAt: str
    updatedAt: str
    status: int
