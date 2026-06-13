import pytest
from data import VALID_INGREDIENTS
from methods.order_methods import OrderMethods
from methods.user_methods import UserMethods
from helpers import *


@pytest.fixture
def api_user():
    return UserMethods()

@pytest.fixture
def create_and_delete_user(api_user):
    email, password, name = generate_random_email_password_and_name()
    response, params = api_user.create_user({
        "email": email,
        "password": password,
        "name": name
    })
    response_json = response.json()
    yield {
        "response": response,
        "user_data": {"email": email, "password": password, "name": name},
        "access_token": response_json.get("accessToken")
    }
    access_token = response_json.get("accessToken")
    if access_token:
        api_user.delete_user(access_token)

@pytest.fixture
def api_order():
    return OrderMethods()

@pytest.fixture
def authorized_user_with_order(api_order, create_and_delete_user):
    user_info = create_and_delete_user
    api_order.create_order(
        ingredients=VALID_INGREDIENTS,
        access_token=user_info["access_token"]
    )
    return user_info

@pytest.fixture
def cleanup_user(api_user):
    access_tokens = []
    yield access_tokens
    for access_token in access_tokens:
        if access_token:
            api_user.delete_user(access_token)