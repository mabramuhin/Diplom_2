import copy
import allure
import pytest


@allure.feature("Auth")
@allure.story("[POST] /api/auth/register - Создание пользователя")
class TestPostRegister:

    @allure.title("Создание уникального пользователя")
    def test_post_register_success_response(self, auth_api, user_data, cleanup_users):
        response = auth_api.post_register(user_data)
        body = response.json()
        expected_keys = {"success", "user", "accessToken", "refreshToken"}
        cleanup_users.append(body["accessToken"])

        assert response.status_code == 200
        assert expected_keys.issubset(body.keys())

        assert body["success"] is True
        assert body["user"]["email"] == user_data["email"]
        assert body["user"]["name"] == user_data["name"]
        assert body["accessToken"].startswith("Bearer ")
        assert body["refreshToken"]

    @allure.title("Создание пользователя, который уже зарегистрирован")
    def test_post_register_existing_user_error(self, auth_api, registered_user_data):
        created_user_credentials = registered_user_data
        response = auth_api.post_register(created_user_credentials)
        body = response.json()

        assert response.status_code == 403

        assert body["success"] is False
        assert body["message"] == "User already exists"

    @allure.title("Создание пользователя без одного из обязательных полей")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_post_register_missing_required_fields_error(self, auth_api, user_data, missing_field):
        missing_field_data = copy.copy(user_data)
        missing_field_data.pop(missing_field)
        response = auth_api.post_register(missing_field_data)
        body = response.json()

        assert response.status_code == 403

        assert body["success"] is False
        assert body["message"] == "Email, password and name are required fields"
