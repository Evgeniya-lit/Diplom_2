
from data import VALID_INGREDIENTS, SINGLE_INGREDIENT, ORDER_WITHOUT_INGREDIENTS_PARAMS, ORDER_ERROR_NOT_ING, ORDER_ERROR_HASH, ORDER_ERROR_NOT_AUTH
import pytest
import allure

class TestOrders:

    @pytest.mark.parametrize("ingredients", [VALID_INGREDIENTS, SINGLE_INGREDIENT])
    @allure.title("Создание заказа с авторизацией и валидными ингредиентами")
    def test_create_order_with_authorization_and_valid_ingredients_1(
            self, api_order, create_and_delete_user, ingredients ):
        access_token = create_and_delete_user["access_token"]
        order_response, order_status = api_order.create_order(ingredients, access_token)
        assert order_status == 200
        assert order_response["success"] is True

    @allure.title("Создание заказа неавторизованным пользователем")
    def test_create_order_without_authorization(self, api_order):
        order_response, order_status = api_order.create_order(VALID_INGREDIENTS)
        order = order_response["order"]
        assert order_status == 200
        assert order_response.get("success") is True
        assert "owner" not in order or order.get("owner") is None

    @allure.title("Создание заказа c невалидным хешем ингридиента")
    def test_create_order_with_invalid_ingredients(self, api_order):
        invalid_ingredients = ["60d3b41abdacab0026a733c6"]
        order_response, order_status = api_order.create_order(invalid_ingredients)
        assert order_status in [400, 500]
        assert order_response.get("success") is False
        assert order_response["message"] == ORDER_ERROR_HASH

    @pytest.mark.parametrize("ingredients, description", ORDER_WITHOUT_INGREDIENTS_PARAMS)
    @allure.title("Создание заказа без ингридиентов")
    def test_create_order_without_valid_ingredients(self, api_order, ingredients, description):
        order_response, order_status = api_order.create_order(ingredients)
        assert order_status == 400
        assert order_response.get("success") is False
        assert order_response["message"] == ORDER_ERROR_NOT_ING

    @allure.title("Получение заказов авторизованным пользователем")
    def test_get_orders_authorized_user_1(self, api_order, authorized_user_with_order):
        access_token = authorized_user_with_order["access_token"]
        response, status = api_order.get_user_orders(access_token=access_token)
        assert status == 200
        assert isinstance(response.get("orders"), list)
        assert len(response["orders"]) > 0

    @allure.title("Получение заказов неавторизованным пользователем")
    def test_get_orders_unauthorized_user(self, api_order):
        response, status = api_order.get_user_orders(access_token=None)
        assert status in [401, 403]
        assert response["success"] is False
        assert response["message"] == ORDER_ERROR_NOT_AUTH
