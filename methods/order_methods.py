from data import BASE_URL, ORDER_URL
import requests
import allure

class OrderMethods:

    def __init__(self):
        self.url = f'{BASE_URL}{ORDER_URL}'

    @allure.step("Создать заказ")
    def create_order(self, ingredients, access_token=None):
        url = f"{self.url}"
        headers = {"Content-Type": "application/json"}
        if access_token:
            headers["Authorization"] = access_token
        payload = {"ingredients": ingredients}
        response = requests.post(url, json=payload, headers=headers)
        return response.json(), response.status_code

    @allure.step("Получить заказы пользователя")
    def get_user_orders(self, access_token):
        headers = {"Authorization": f"{access_token}"}
        response = requests.get(self.url, headers=headers)
        return response.json(), response.status_code

