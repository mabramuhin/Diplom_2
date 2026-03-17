from api_clients.base_client import BaseClient
from config.endpoints import INGREDIENTS_PATH


class IngredientsAPI(BaseClient):
    def get_ingredients(self):
        return self.get(INGREDIENTS_PATH)
