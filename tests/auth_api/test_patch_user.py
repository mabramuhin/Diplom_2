import copy
import allure
import pytest

@allure.feature("Auth")
@allure.story("[PATCH] /api/auth/user - Изменение данных пользователя")
class TestPatchUser:

    @allure.title("Изменение данных пользователя с авторизацией")
    @pytest.mark.parametrize("changed_credential", ["email", "password", "name"])
    def test_patch_user_with_authorization_success_response(self, authorized_auth_api, registered_user_data, changed_credential):
        user_credentials = copy.copy(registered_user_data)
        user_credentials[changed_credential] = f"changed_{user_credentials[changed_credential]}"
        patch_user_response = authorized_auth_api.patch_user(user_credentials)
        body = patch_user_response.json()
        expected_keys = {"success", "user"}

        assert patch_user_response.status_code == 200
        assert expected_keys.issubset(body.keys())

        assert body["success"] is True
        assert body["user"]["email"] == user_credentials["email"]
        assert body["user"]["name"] == user_credentials["name"]


    @allure.title("Изменение данных пользователя без авторизации")
    @pytest.mark.parametrize("changed_credential", ["email", "password", "name"])
    def test_patch_user_without_authorization_error(self, auth_api, registered_user_data, changed_credential):
        user_credentials = copy.copy(registered_user_data)
        user_credentials[changed_credential] = f"changed_{user_credentials[changed_credential]}"
        patch_user_response = auth_api.patch_user(user_credentials)
        body = patch_user_response.json()

        assert patch_user_response.status_code == 401

        assert body["success"] is False
        assert body["message"] == "You should be authorised"
