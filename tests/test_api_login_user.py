import pytest
import allure
from conftest import *
from config import *
from helpers import *


@allure.epic("Логин пользователя")
@allure.tag('login user')
@pytest.mark.api
class TestApiLoginUser:

    @allure.title("Проверка успешной авторизации пользователя")
    def test_api_success_login_user_view_id_and_status_code_200(self,api, registration_user):
        '''Тест проеряет успешную авторизацю пользователя через api, запрос возвращает поля [success,email,name,accessToken, refreshToken] при успешной авторизации '''
        payload = {
            "email": registration_user["email"],
            "password":registration_user["password"],
        }
        # отправляем запрос на авторизацию пользователя и сохраняем ответ в переменную response
        with allure.step('Отправляем POST-запрос для авторизации пользователя'):
            response = api.post(path = LOGIN_URL, json = payload)
            body = response.json()
        with allure.step('Проверяем статус код'):
            status_code = response.status_code
            assert status_code == 200, f'Неверный status code ответ. Ожидали: "200"; Получили: {status_code}; Ответ:"{body}"'
        with allure.step('Проверяем тело ответа'):
            assert body.get("success") is True, (f'Ошибка авторизации пользователя: {body}')
            assert body.get("accessToken"), f'Отсутствует поле accessToken: {body}'
            assert body.get("refreshToken"), f'Отсутствует поле refreshToken: {body}'
            assert body["user"]["email"] == registration_user["email"], f'Отсутствует поле email: {body}'
            assert body["user"]["name"] == registration_user["name"], f'Отсутствует поле name: {body}'

    @pytest.mark.parametrize('wrong_value, message',[
        pytest.param({"email": "ninja_111111111@email.ru"},'Неверный email', id='wrong_email'),
        pytest.param({"password": "123123123"},'Неверный password', id='wrong_password'),
        pytest.param({"email": "wrong_email@email.ru","password": "wrong_password_123"},'Неверный email и password', id='wrong_email_and_password'),
    ])
    def test_api_fail_login_user_with_incorrect_credentials_returns_error(self,api,registration_user,wrong_value, message):
        '''Тест проеряет что, запрос возвращает ошибку {"success": false, "message": "email or password are incorrect"}, если неправильно указать логин или пароль'''
        allure.dynamic.title(f"Логин с некорректными данными:{message}")
        payload = {
            "email": registration_user["email"],
            "password":registration_user["password"],
        }
        payload.update(wrong_value)
        # отправляем запрос на авторизацию пользователя и сохраняем ответ в переменную response
        with allure.step('Отправляем POST-запрос для авторизации пользователя'):
            response = api.post(path = LOGIN_URL, json = payload)
            body = response.json()
        with allure.step('Проверяем статус код'):
            status_code = response.status_code
            assert status_code == 401, f'Неверный status code ответ. Ожидали: "401"; Получили: {status_code}; Ответ:"{body}"'
        with allure.step('Проверяем тело ответа'):
            assert body.get("success") is False, (f'Ожидали поле "success":false, получили : {body}')
            assert body.get("message") == ERROR_LOGIN, (f'Ожидали "{ERROR_LOGIN}", получили: {body}')
    