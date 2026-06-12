import requests
import json
import allure
from data import *
from helpers import generate_random_email_password_and_name

class UserMethods:

    def __init__(self):
        self.url = f'{BASE_URL}{AUTH_URL}'

    @allure.step("Создать пользователя")
    def create_user(self, params=None):
        if params is None:
            params = generate_random_email_password_and_name()
        response = requests.post(f'{self.url}/register', json=params)
        return response, params

    @allure.step("Логин пользователя в системе")
    def login_user(self, email, password):
        response = requests.post(f'{self.url}/login', json={"email": email, "password": password})
        try:
            return response.json(), response.status_code
        except json.JSONDecodeError:
            return response.text, response.status_code

    @allure.step("Удаление пользователя")
    def delete_user(self, access_token):
        headers = {"Authorization": access_token}
        response = requests.delete(f'{self.url}/user', headers=headers)
        try:
            return response.json(), response.status_code
        except json.JSONDecodeError:
            return response.text, response.status_code

    @allure.step("Выход пользователя из системы")
    def logout_user(self, refresh_token):
        payload = {"token": refresh_token}
        response = requests.post(f'{self.url}/logout', json=payload)
        try:
            return response.json(), response.status_code
        except json.JSONDecodeError:
            return response.text, response.status_code

    @allure.step("Получение данных пользователя")
    def get_data_user(self, access_token):
        headers = {"Authorization": access_token}
        response = requests.get(f'{self.url}/user', headers=headers)
        try:
            return response.json(), response.status_code
        except json.JSONDecodeError:
            return response.text, response.status_code

    @allure.step("Обновление данных пользователя")
    def update_data_user(self, access_token, update_data):
        headers = {"Authorization": access_token}
        response = requests.patch(f'{self.url}/user', headers=headers, json=update_data)
        try:
            return response.json(), response.status_code
        except json.JSONDecodeError:
            return response.text, response.status_code