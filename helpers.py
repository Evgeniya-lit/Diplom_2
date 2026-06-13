import random
import string
from data import ALL_USER_FIELDS

def generate_random_email_password_and_name():
    email = f"test_{''.join(random.choices(string.ascii_lowercase, k=5))}@{''.join(random.choices(string.ascii_lowercase, k=3))}.ru"
    password = ''.join(random.choices(string.ascii_letters + string.digits, k=10))
    name = ''.join(random.choices(string.ascii_letters, k=8))
    return email, password, name

def verify_data_updated(actual_data: dict, original_data: dict, expected_updates: dict) -> list:
    mismatches = []
    for field, expected_value in expected_updates.items():
        actual_value = actual_data.get(field)
        if actual_value != expected_value:
            mismatches.append(
                f"Поле '{field}' не обновилось!\n"
                f"  Ожидалось: '{expected_value}'\n"
                f"  Фактически: '{actual_value}'"
            )
    unchanged_fields = ALL_USER_FIELDS - set(expected_updates.keys())
    for field in unchanged_fields:
        if actual_data.get(field) != original_data.get(field):
            mismatches.append(
                f"Поле '{field}' не должно было измениться!\n"
                f"  Было: '{original_data.get(field)}'\n"
                f"  Стало: '{actual_data.get(field)}'"
            )
    return mismatches

def verify_user_update_response(original: dict, response: dict, saved: dict, update_data: dict) -> list:
    errors = []
    errors.extend(verify_api_success(response.pop("status_code"), response))
    if "user" in response:
        errors.extend(verify_data_updated(response["user"], original["user"], update_data))
    if saved and "user" in saved:
        errors.extend(verify_data_updated(saved["user"], original["user"], update_data))
    return errors

def verify_api_success(status_code: int, response: dict, expected_status: int = 200) -> list:
    errors = []
    if status_code != expected_status:
        errors.append(f"API status: ожидался {expected_status}, получен {status_code}")
    if not response.get("success"):
        errors.append(f"API success: ожидался True, получен {response.get('success')}")
    return errors

def generate_user_data():
    email, password, name = generate_random_email_password_and_name()
    return {"email": email, "password": password, "name": name}