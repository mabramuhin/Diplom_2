import allure

@allure.feature("Orders")
@allure.story("[GET] /api/orders - Получение заказов пользователя")
class TestGetOrders:

    @allure.title("Получение заказов пользователя с авторизацией")
    def test_get_orders_with_authorization_success_response(self, authorized_orders_api):
        get_orders_response = authorized_orders_api.get_orders()
        body = get_orders_response.json()
        expected_keys = {"success", "orders", "total", "totalToday"}

        assert get_orders_response.status_code == 200
        assert expected_keys.issubset(body.keys())

        assert body["success"] is True


    @allure.title("Получение заказов пользователя без авторизации")
    def test_get_orders_without_authorization_error(self, orders_api):
        get_orders_response = orders_api.get_orders()
        body = get_orders_response.json()

        assert get_orders_response.status_code == 401

        assert body["success"] is False
        assert body["message"] == "You should be authorised"
