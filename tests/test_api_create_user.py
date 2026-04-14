import pytest
import allure
from conftest import *
from config import *
from helpers import *


@allure.epic("Создание пользователя")
@allure.tag('create user')
@pytest.mark.api
class TestApiCreateUser:

    @allure.title("Проверка создания уникального пользователя")
    def test_api_success_create_user_view_success_data_and_status_code_200(self, api, delete_user):
        """Тест проверяет создание уникального пользователя через api, запрос возвращает поля [success,email,name,accessToken, refreshToken] при успешной регистрации"""
        payload = {
            "email":generate_email(),
            "password":generate_password(),
            "name":generate_login()
        }# собираем тело запроса
        # отправляем запрос на регистрацию пользователя и сохраняем ответ в переменную response
        with allure.step('Отправляем POST запрос для регистрации пользователя'):
            response = api.post(path = REGISTRATION_URL, json = payload)
        with allure.step('Проверяем статус код'):
            status_code = response.status_code
            assert status_code == 200, f'Неверный status code ответ. Ожидали: "200"; Получили: {status_code}'
        with allure.step('Проверяем что пользователь был создан'):
            body = response.json()
            assert body.get("success") is True, (f'Ошибка создания пользователя: {body}')
            assert body.get("accessToken"), f'Отсутствует поле accessToken: {body}'
            delete_user['token'] = body.get("accessToken")
            assert body.get("refreshToken"), f'Отсутствует поле refreshToken: {body}'
            assert body["user"]["email"] == payload["email"], f'Отсутствует поле email: {body}'
            assert body["user"]["name"] == payload["name"], f'Отсутствует поле name: {body}'

    @allure.title("Проверка уникальности пользователя при регистрации")
    def test_api_fail_create_identical_user_view_error_response_and_status_code_403(self, api, registration_user):
        '''Тест проеряет, что нельзя создать двух одинаковых пользователей через api и возвращает {"success": false,"message": "User already exists"}'''
        payload = {
            "email": registration_user["email"],
            "password":registration_user["password"],
            "name":registration_user["name"]
        }
        with allure.step('Отправляем POST запрос для регистрации пользователя'):
            response = api.post(path = REGISTRATION_URL, json = payload)
        with allure.step('Проверяем статус код'):
            status_code = response.status_code
            assert status_code == 403, f'Неверный status code ответа. Ожидали: "403"; Получили: {response.json()}'
        with allure.step('Проверяем тело ответа'):
            body = response.json()
            assert body.get("success") is False, (f'Ожидали поле "success":false; получили : {body}')
            assert body.get("message") == ERROR_REGISTRATION_INDENTICAL_USER, (f'Был создан дубликат пользователя')
    
    @pytest.mark.parametrize('payload, message',[
        pytest.param( {"email": 'test_user@email.ru',"name": 'Naruto'},'Отсутствует поле "password"', id='missing_field_password'),
        pytest.param( {"password": '123123123',"name": 'Naruto'},'Отсутствует поле "login"', id='missing_field_email'),
        pytest.param( {"email": 'test_user@email.ru',"password": '123123123'},'Отсутствует поле "name"', id='missing_field_name')
    ],)
    def test_api_fail_create_user_should_return_error_when_field_is_missing(self, api, payload, message):
        '''Тест проеряет, что если одного из обязательных полей нет при регистрации курьера, запрос возвращает ошибку {"message": "message": "Недостаточно данных для создания учетной записи"}'''
        allure.dynamic.title(f"Проверка на обязательные поля:{message}")
        with allure.step('Отправляем POST запрос для регистрации пользователя'):
            response = api.post(path = REGISTRATION_URL, json = payload)
        with allure.step('Проверяем статус код'):
            status_code = response.status_code
            assert status_code == 403, f'Неверный status code ответ. Ожидали: "403"; Получили: {status_code}'
        with allure.step('Проверяем тело ответа'):
            body = response.json()
            assert body.get("success") is False, (f'Ожидали поле "success":false; получили : {body}')
            assert body.get("message") == ERROR_REGISTRATION_MISSING_FIELD, (f'Был создан пользователь без ключевого поля')