import pytest
import allure
from conftest import *
from config import *
from helpers import *


@allure.epic("Создание заказа")
@allure.tag('create order')
@pytest.mark.api
class TestApiCreateOrder:

    @allure.title("Создание заказа с авторизацией")
    def test_api_success_create_order_with_auth_view_success_data_and_status_code_200(self, api, registration_user):
        '''Тест проеряет успешное создание заказа через api, запрос возвращает поля [success,name,number,order] при успешной авторизации'''
        payload = {
            "ingredients": INGRIDIENTS_HASH
        }
        with allure.step('Отправляем POST-запрос для создания заказа'):
            response = api.post(path=ORDERS_URL,json=payload,headers={"Authorization": registration_user["token"]})
            body = response.json()
        with allure.step('Проверяем статус код'):
            status_code = response.status_code
            assert status_code == 200, f'Неверный status code ответ. Ожидали: "200"; Получили: {status_code}; Ответ:"{body}"'
        with allure.step('Проверяем тело ответа'):
            assert body.get("success") is True
            assert "name" in body, 'Отсутствует поле "name" в ответе запроса'
            assert "order" in body, 'Отсутствует поле "order" в ответе запроса'
            assert "number" in body["order"], 'Отсутствует поле "number" в ответе запроса'

    @allure.title("Создание заказа без авторизации")
    def test_api_success_create_order_without_auth_view_success_data_and_status_code_200(self,api):
        '''Тест проеряет успешное создание заказа через api, запрос возвращает поля [success,name,number,order] без авторизации '''
        payload = {
            "ingredients": INGRIDIENTS_HASH
        }
        with allure.step('Отправляем POST-запрос для создания заказа'):
            response = api.post(path=ORDERS_URL,json=payload)
            body = response.json()
        with allure.step('Проверяем статус код'):
            status_code = response.status_code
            assert status_code == 200, f'Неверный status code ответ. Ожидали: "200"; Получили: {status_code}; Ответ:"{body}"'
        with allure.step('Проверяем тело ответа'):
            assert body.get("success") is True
            assert "name" in body, 'Отсутствует поле "name" в ответе запроса'
            assert "order" in body, 'Отсутствует поле "order" в ответе запроса'
            assert "number" in body["order"], 'Отсутствует поле "number" в ответе запроса'

    @allure.title("Создание заказа без ингридиентов")
    def test_api_fail_create_order_without_ingredients_view_error_response_and_status_code_400(self,api):
        '''Тест проеряет что, запрос на создание возвращает ошибку {"success": false, "message": "Ingredient ids must be provided"} '''
        payload = {
            "ingredients": []
        }
        with allure.step('Отправляем POST-запрос для создания заказа'):
            response = api.post(path=ORDERS_URL,json=payload)
            body = response.json()
        with allure.step('Проверяем статус код'):
            status_code = response.status_code
            assert status_code == 400, f'Неверный status code ответ. Ожидали: "400"; Получили: {status_code}; Ответ:"{body}"'
        with allure.step('Проверяем тело ответа'):
            assert body.get("success") is False, (f'Ожидали поле "success":false, получили : {body}')
            assert body.get("message") == ERROR_CREATE_ORDER, (f'Ожидали "{ERROR_CREATE_ORDER}", получили: {body}')

    @pytest.mark.parametrize(
        "ingredients, message",[
            pytest.param(["invalid_hash_123"], "Один невалидный хеш",id="single_invalid_hash"),
            pytest.param(["123", "456"],"Несколько невалидных хешей",id="multiple_invalid_hashes"),
            pytest.param([""],"Пустая строка как хеш",id="empty_string_hash")
        ]
    )
    def test_api_fail_create_order_with_invalid_ingredient_hash(self, api, ingredients, message):
        """Тест проверяет, что при невалидных хешах ингредиентов возвращается 500 ошибка"""
        allure.dynamic.title(f"Создание заказа с неверным хешем ингредиентов: {message}")
        payload = {"ingredients": ingredients}
        with allure.step("Отправляем POST-запрос на создание заказа"):
            response = api.post(path=ORDERS_URL, json=payload)
        with allure.step("Проверяем статус код"):
            assert response.status_code == 500, f'Ожидали 500, получили {response.status_code}. Ответ: {response.text}'