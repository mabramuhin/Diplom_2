import copy
import allure
import pytest

@allure.feature("Auth")
@allure.story("[POST] /api/auth/login - Логин пользователя")
class TestPostLogin:

    @allure.title("Логин под существующим пользователем")
    def test_login_success_response(self, auth_api, registered_user_data):
        login_response = auth_api.post_login(registered_user_data)
        expected_keys = {"success", "user", "accessToken", "refreshToken"}
        body = login_response.json()

        assert login_response.status_code == 200
        assert expected_keys.issubset(body.keys())

        assert body["success"] is True
        assert body["user"]["email"] == registered_user_data["email"]
        assert body["user"]["name"] == registered_user_data["name"]
        assert body["accessToken"].startswith("Bearer ")
        assert body["refreshToken"]


    @allure.title("Логин с неверным логином и паролем")
    @pytest.mark.parametrize("wrong_credential", ["email", "password"])
    def test_login_wrong_credentials_error(self, auth_api, registered_user_data, wrong_credential):
        user_credentials = copy.copy(registered_user_data)
        user_credentials[wrong_credential] = "wrong_credential"
        login_response = auth_api.post_login(user_credentials)
        body = login_response.json()

        assert login_response.status_code == 401

        assert body["success"] is False
        assert body["message"] == "email or password are incorrect"
