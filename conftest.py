import random

import pytest
from api_clients.auth_api import AuthAPI
from api_clients.ingredients_api import IngredientsAPI
from api_clients.orders_api import OrdersAPI
from data.user_data import UserData


@pytest.fixture
def auth_api():
    return AuthAPI()

@pytest.fixture
def orders_api():
    return OrdersAPI()

@pytest.fixture
def ingredients_api():
    return IngredientsAPI()

@pytest.fixture
def user_data():
    return UserData.generate().to_dict()

@pytest.fixture
def cleanup_users():
    users_tokens = []

    yield users_tokens

    for user_token in users_tokens:
        AuthAPI(token=user_token).delete_user()

@pytest.fixture
def registered_user_data(auth_api, user_data, cleanup_users):
    response = auth_api.post_register(user_data)

    if response.status_code == 200:
        cleanup_users.append(response.json()["accessToken"])

    return user_data

@pytest.fixture
def auth_token(registered_user_data):
    response = AuthAPI().post_login(registered_user_data)
    return response.json()["accessToken"]

@pytest.fixture
def authorized_orders_api(auth_token):
    return OrdersAPI(token=auth_token)

@pytest.fixture
def authorized_auth_api(auth_token):
    return AuthAPI(token=auth_token)

@pytest.fixture
def ingredient_hash_list(ingredients_api):
    ingredients_data = ingredients_api.get_ingredients().json()["data"]
    ingredient_hash = random.choice(ingredients_data)["_id"]

    return [ingredient_hash]
