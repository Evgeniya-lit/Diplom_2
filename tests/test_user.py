import allure
import pytest
from conftest import api_user
from data import TEXT_ERROR_USER, TEXT_ERROR_USER_1, MISSING_FIELD_PARAMS, INVALID_PASSWORD, INVALID_EMAIL, TEXT_ERROR_USER_2, UPDATE_USER, NEW_PASSWORD, UPDATE_USER_NOT_AUTH, MESSAGE_NOT_AUTH
from helpers import verify_user_update_response, generate_user_data

class TestUser:
    @allure.title("Успешное создание уникального пользователя")
    def test_create_unique_user_success(self, api_user, cleanup_user):
        user_data = generate_user_data()
        response, params = api_user.create_user(user_data)
        cleanup_user.append(response.json().get("accessToken"))
        assert response.status_code == 200
        assert "accessToken" in response.json().keys()

    @allure.title("Создание пользователя, который уже зарегистрирован")
    def test_create_duplicate_user_error(self, api_user, create_and_delete_user):
        user_data = create_and_delete_user["user_data"]
        duplicate_response, duplicate_params = api_user.create_user(user_data)
        error_body = duplicate_response.json()
        assert duplicate_response.status_code == 403
        assert error_body["message"] == TEXT_ERROR_USER

    @pytest.mark.parametrize("user_params", MISSING_FIELD_PARAMS)
    @allure.title("Создание пользователя без обязательного поля")
    def test_create_user_without_required_field_error(self, api_user, user_params):
        response, _ = api_user.create_user(user_params)
        response_body = response.json()
        assert response.status_code == 403
        assert response_body["message"] == TEXT_ERROR_USER_1

    @allure.title("Успешный логин под существующим пользователем")
    def test_login_existing_user_success(self, api_user, create_and_delete_user):
        user_data = create_and_delete_user["user_data"]
        email = user_data["email"]
        password = user_data["password"]
        response_body, status_code = api_user.login_user(email, password)
        assert status_code == 200
        assert response_body["success"] is True
        assert "accessToken" in response_body

    @allure.title("Логин с неверным логином и паролем")
    def test_login_with_invalid_credentials(self, api_user):
        response_body, status_code = api_user.login_user( INVALID_EMAIL, INVALID_PASSWORD)
        assert status_code == 401
        assert response_body["message"] == TEXT_ERROR_USER_2

    @allure.title("Обновление почты или имени для авторизованного пользователя")
    @pytest.mark.parametrize("update_data", UPDATE_USER)
    def test_update_user_data_with_auth(self, api_user, create_and_delete_user, update_data):
        access_token = create_and_delete_user["access_token"]
        original = api_user.get_data_user(access_token)[0]
        response_json, status_code = api_user.update_data_user(access_token, update_data)
        response_json["status_code"] = status_code
        saved = api_user.get_data_user(access_token)[0]
        errors = verify_user_update_response(original, response_json, saved, update_data)
        assert not errors

    @allure.title("Обновление пароля для авторизованного пользователя")
    def test_update_password_with_auth(self, api_user, create_and_delete_user):
        access_token = create_and_delete_user["access_token"]
        original_email = create_and_delete_user["user_data"]["email"]
        api_user.update_data_user(access_token, {"password": NEW_PASSWORD})
        login_response, login_status = api_user.login_user(original_email,NEW_PASSWORD)
        assert login_status == 200

    @allure.title("Обновление данных для неавторизованного пользователя")
    @pytest.mark.parametrize("update_data", UPDATE_USER_NOT_AUTH)
    def test_update_user_data_without_auth(self, api_user, update_data):
        response_json, status_code = api_user.update_data_user(None, update_data)
        assert status_code == 401
        assert not response_json["success"]
        assert response_json["message"] == MESSAGE_NOT_AUTH