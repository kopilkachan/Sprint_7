from api.api_order import OrderApi
import pytest
from data import OrderData
import allure


class TestOrder:

    @allure.title('Создание заказов с 0, 1, 2 параметрами цвета')
    @pytest.mark.parametrize("order_data", OrderData.ALL_ORDERS)
    def test_create_orders_diff_color_201(self, order_data):
        with allure.step("Отправить POST запрос на создание заказа"):
            response = OrderApi.create_order(order_data)
            assert response.status_code == 201
            assert type(response.json().get('track')) is int

    @allure.title('Проверка типа тела списка заказов')
    def test_check_ordres_body_is_list(self):
        with allure.step('get-запрос на получение списка заказов'):
            response = OrderApi.get_order_body_list()
            assert type(response.json().get('orders')) is list
