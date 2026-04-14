import pytest
import allure
from conftest import *
from config import *
from helpers import *


@allure.epic("Получение заказа пользователя")
@allure.tag('get order user')
@pytest.mark.api
class TestApiGetOrderUser:

    @allure.title("Получение заказа авторизованного пользователя")
    def test_api_success_get_user_orders_with_auth_returns_orders(self, api, create_order):
        """Тест проверяет, что авторизованный пользователь может получить список своих заказов"""
        token = create_order
        with allure.step("Отправляем GET-запрос на получение заказов пользователя"):
            response = api.get(path=ORDERS_URL,headers={"Authorization":token})
            body = response.json()
        with allure.step("Проверяем статус код"):
            assert response.status_code == 200, (f'Ожидали 200, получили {response.status_code}. Ответ: {body}')
        with allure.step("Проверяем тело ответа"):
            assert body.get("success") is True, f'Ожидали success=True, получили: {body}'
            assert "orders" in body, f'В ответе отсутствует поле orders: {body}'

    @allure.title("Получение заказа не авторизованного пользователя")
    def test_api_fail_get_user_orders_without_auth_returns_401(self, api):
        """Тест проверяет, что без авторизации нельзя получить список заказов пользователя"""
        with allure.step("Отправляем GET-запрос на получение заказов пользователя"):
            response = api.get(path=ORDERS_URL)
            body = response.json()
        with allure.step("Проверяем статус код"):
            assert response.status_code == 401, f'Ожидали 401, получили {response.status_code}. Ответ: {body}'
        with allure.step("Проверяем тело ответа"):
            assert body.get("success") is False, f'Ожидали success=False, получили: {body}'
            assert body.get("message") == ERROR_AUTH, f'Ожидали сообщение {ERROR_AUTH}, получили: {body}'
    