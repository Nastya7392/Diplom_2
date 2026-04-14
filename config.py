#================CONSTANT URLS================
BASE_URL = 'https://stellarburgers.education-services.ru'
INGRIDIENTS_URL = f'/api/ingredients'
ORDERS_URL = f'/api/orders'
PASSWORD_RESET_URL = f'/api/v1/password-reset'
REGISTRATION_URL = f'/api/auth/register'
LOGIN_URL = f'/api/auth/login'
LOGOUT_URL = f'/api/auth/logout'
USER_URL = f'/api/auth/user'
ALL_ORDERS_URL= f'/api/orders/all'
#================DATA================
INGRIDIENTS_HASH = ["61c0c5a71d1f82001bdaaa6d"]
ERROR_REGISTRATION_INDENTICAL_USER = "User already exists"
ERROR_REGISTRATION_MISSING_FIELD = "Email, password and name are required fields"
ERROR_LOGIN = "email or password are incorrect"
ERROR_AUTH =  "You should be authorised"
ERROR_CREATE_ORDER =  "Ingredient ids must be provided"

