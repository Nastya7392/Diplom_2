import pytest
import allure
from config import *
from helpers import *
from api_client import ApiClient

@pytest.fixture
def api():
    """Фикстура для создания объекта класса ApiClient"""
    with allure.step('Открываем сессию api'):
        client = ApiClient()
    yield client
    with allure.step('Закрываем сессию api'):
        client.close()

@pytest.fixture
def delete_user(api):
    """Фикстура для удаления пользователя после теста"""
    user_data = {}
    yield user_data
    token = user_data.get("token")
    if token:
        delete_user_by_token(api, token)

@pytest.fixture
def registration_user(api):
    """Фикстура для регистрации пользователя и удаления его после теста"""
    user = registration_new_user_and_return_login_password(api)
    yield user
    token = user.get("token")
    if token:
        delete_user_by_token(api, token)

@pytest.fixture
def create_order(api, registration_user):
    """Фикстура для регистрации пользователя и удаления его после теста"""
    token = registration_user.get("token")
    if token:
        create_new_order_user(api, token)
        return token