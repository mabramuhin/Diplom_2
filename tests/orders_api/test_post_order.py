import allure

from data.order_data import OrderData


@allure.feature("Orders")
@allure.story("[POST] /api/orders - Создание заказа")
class TestPatchUser:

    @allure.title("Создание заказа с авторизацией")
    def test_post_order_with_authorization_success_response(self, authorized_orders_api, ingredient_hash_list):
        order_payload = OrderData.valid(ingredient_hash_list).to_dict()
        create_order_response = authorized_orders_api.post_order(order_payload)
        body = create_order_response.json()
        expected_keys = {"success", "name", "order"}
        expected_order_keys = {"ingredients", "owner", "status", "number", "price"}

        assert create_order_response.status_code == 200
        assert expected_keys.issubset(body.keys())
        assert expected_order_keys.issubset(body["order"].keys())

        assert body["success"] is True


    @allure.title("Создание заказа без авторизации")
    def test_post_order_without_authorization_error(self, orders_api, ingredient_hash_list):
        order_payload = OrderData.valid(ingredient_hash_list).to_dict()
        create_order_response = orders_api.post_order(order_payload)
        body = create_order_response.json()
        expected_keys = {"success", "name", "order"}

        assert create_order_response.status_code == 200
        assert expected_keys.issubset(body.keys())
        assert "number" in body["order"].keys()

        assert body["success"] is True

    @allure.title("Создание заказа без ингредиентов")
    def test_post_order_without_ingredients_error(self, orders_api):
        order_payload = OrderData.empty().to_dict()
        create_order_response = orders_api.post_order(order_payload)
        body = create_order_response.json()

        assert create_order_response.status_code == 400

        assert body["success"] is False
        assert body["message"] == "Ingredient ids must be provided"

    @allure.title("Создание заказа с неверным хешем ингредиента")
    def test_post_order_with_incorrect_ingredient_hash_error(self, orders_api):
        order_payload = OrderData.invalid_hash().to_dict()
        create_order_response = orders_api.post_order(order_payload)

        assert create_order_response.status_code == 500
