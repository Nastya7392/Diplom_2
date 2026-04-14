import allure
import uuid
import random
import string
from config import *

# метод генерирует строку, состоящую только из букв нижнего регистра, в качестве параметра передаём длину строки
@allure.step('Генерируем пароль')
def generate_password() -> str:
    """Функция для генерации пароля"""
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for i in range(8))
    return random_string

@allure.step('Генерируем логин')
def generate_login() -> str:
    """Функция для генерации логина"""
    return f"test_{uuid.uuid4().hex[:8]}"

@allure.step('Генерируем логин')
def generate_email() -> str:
    """Функция для генерации email"""
    return f"{uuid.uuid4().hex[:8]}@email.ru"

def delete_user_by_token(api, token:str) -> None:
    with allure.step(f'Удляем пользователя'):
        api.delete(path = USER_URL, headers={"Authorization": token})

def registration_new_user_and_return_login_password(api) -> dict:
    """Функция для регистрации пользователя"""
    with allure.step(f'Регистрируем пользоваетля'):
        login_pass = {}
        payload = {
            "email":generate_email(),
            "password":generate_password(),
            "name":generate_login()
        }# собираем тело запроса
        # отправляем запрос на регистрацию пользователя и сохраняем ответ в переменную response
        with allure.step('Отправляем POST запрос для регистрации пользователя'):
            response = api.post(path = REGISTRATION_URL, json = payload)
        if response.status_code == 200:
            body = response.json()
            login_pass['email'] = payload['email']
            login_pass["password"] = payload["password"]
            login_pass["name"] = payload["name"]
            login_pass["token"] = body.get("accessToken")
        return login_pass
    
def create_new_order_user(api, token:str) -> None:
    """Функция для создания заказа пользователя"""
    with allure.step(f'Созадем заказ авторизованного пользователя'):
        payload = {"ingredients": INGRIDIENTS_HASH}
        api.post(path=ORDERS_URL,json=payload,headers={"Authorization": token})