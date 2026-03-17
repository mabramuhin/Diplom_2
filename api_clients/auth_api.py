from api_clients.base_client import BaseClient
from config.endpoints import LOGIN_PATH, REGISTER_PATH, USER_PATH


class AuthAPI(BaseClient):
    def post_register(self, data: dict):
        return self.post(REGISTER_PATH, data)

    def post_login(self, data: dict):
        return self.post(LOGIN_PATH, data)

    def delete_user(self):
        return self.delete(USER_PATH)

    def patch_user(self, data: dict):
        return self.patch(USER_PATH, data)
