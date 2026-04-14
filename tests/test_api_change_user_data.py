import pytest
import allure
from conftest import *
from config import *
from helpers import *


@allure.epic("Изменение данных пользователя")
@allure.tag('change user data')
@pytest.mark.api
class TestApiChangeDataUser:
    
    @pytest.mark.parametrize('change_data, message',[
        pytest.param({"email": "ninja_111111111@email.ru"},'Новый email', id='new_email'),
        pytest.param({"name": "Naruto"},'Новый name', id='new_name'),
        pytest.param({"email": "inja_111111111@email.ru","name": "Naruto"},'Новый email и name', id='new_email_and_name'),
    ])
    def test_api_success_change_data_user_view_success_data_and_status_code_200(self,api, registration_user, change_data, message):
        '''Тест проеряет успешное изменение данных пользователя через api, запрос возвращает поля [success,email,name] при успешном изменении полей '''
        allure.dynamic.title(f"Проверка изменения полей:{message}")
        payload = change_data
        # отправляем запрос на изменение данных пользователя и сохраняем ответ в переменную response
        with allure.step('Отправляем PATCH-запрос для изменения данных пользователя'):
            response = api.patch(path = USER_URL, json = payload, headers={"Authorization":  registration_user['token']})
            body = response.json()
        with allure.step('Проверяем статус код'):
            status_code = response.status_code
            assert status_code == 200, f'Неверный status code ответ. Ожидали: "200"; Получили: {status_code}; Ответ:"{body}"'
        with allure.step('Проверяем тело ответа'):
            assert body.get("success") is True, (f'Ошибка авторизации пользователя: {body}')
            expected_email = change_data.get("email", registration_user["email"])
            expected_name = change_data.get("name", registration_user["name"])
            assert body["user"]["email"] == expected_email, f'Ожидали email={expected_email}, получили {body["user"]["email"]}'
            assert body["user"]["name"] == expected_name, f'Ожидали name={expected_name}, получили {body["user"]["name"]}'
            

    @pytest.mark.parametrize('change_data, message',[
        pytest.param({"email": "ninja_111111111@email.ru"},'Новый email', id='new_email'),
        pytest.param({"name": "Naruto"},'Новый name', id='new_name'),
    ])
    def test_api_fail_change_data_user_not_authorized_view_error_response_and_status_code_401(self,api, change_data, message):
        '''Тест проеряет что, запрос на ищменение данных пользователя без авторизации возвращает ошибку {"success": false, "message": "email or password are incorrect"}'''
        allure.dynamic.title(f"Проверка изменения полей без авторизации:{message}")
        payload = change_data
        # отправляем запрос на изменение данных пользователя и сохраняем ответ в переменную response
        with allure.step('Отправляем PATCH-запрос для изменения данных пользователя'):
            response = api.patch(path = USER_URL, json = payload)
            body = response.json()
        with allure.step('Проверяем статус код'):
            status_code = response.status_code
            assert status_code == 401, f'Неверный status code ответ. Ожидали: "401"; Получили: {status_code}; Ответ:"{body}"'
        with allure.step('Проверяем тело ответа'):
            assert body.get("success") is False, (f'Ожидали поле "success":false, получили : {body}')
            assert body.get("message") == ERROR_AUTH , (f'Ожидали "{ERROR_AUTH}", получили: {body}')