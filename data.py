BASE_URL = 'https://qa-stellarburgers.education-services.ru/'
AUTH_URL = 'api/auth/'
ORDER_URL = 'api/orders/'

TEXT_ERROR_USER = 'User already exists'
TEXT_ERROR_USER_1 = 'Email, password and name are required fields'
TEXT_ERROR_USER_2 = 'email or password are incorrect'
MESSAGE_NOT_AUTH = "You should be authorised"
ORDER_ERROR_HASH = "One or more ids provided are incorrect"
ORDER_ERROR_NOT_ING = "Ingredient ids must be provided"
ORDER_ERROR_NOT_AUTH = "You should be authorised"

MISSING_FIELD_PARAMS = [
    {"email": "", "password": "validPassword123", "name": "TestUser"},
    {"email": "valid@email.ru", "password": "", "name": "TestUser"},
    {"email": "valid@email.ru", "password": "validPassword123", "name": ""},
]

INVALID_EMAIL = "test_email@test.com"
INVALID_PASSWORD = "test_password_123"
NEW_PASSWORD = "Updated_password_only"
ALL_USER_FIELDS = {"email", "name"}
UPDATE_USER = [
    {"name": "Updated Name Only"},
    {"email": "only.email.updated@test.ru"}
]

UPDATE_USER_NOT_AUTH = [
    {"name": "test_name"},
    {"email": "test@email.com"},
    {"password": "new_password_123"},
]

VALID_INGREDIENTS = [
    "691577430cc94f001a65b859",
    "691577430cc94f001a65b862"
]

SINGLE_INGREDIENT = ["691577430cc94f001a65b859"]

ORDER_WITHOUT_INGREDIENTS_PARAMS = [
    ([], "пустой список"),
    (None, "None (ингредиенты не переданы)"),
]