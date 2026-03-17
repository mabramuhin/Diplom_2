from api_clients.base_client import BaseClient
from config.endpoints import ORDERS_PATH


class OrdersAPI(BaseClient):
    def post_order(self, data: dict):
        return self.post(ORDERS_PATH, data)

    def get_orders(self):
        return self.get(ORDERS_PATH)
