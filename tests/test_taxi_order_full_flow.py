import pytest
import allure
from data.test_data import RouteData


class TestTaxiFinalOrder:

    @allure.feature("Заказ такси")
    @allure.story("Полный цикл: от ввода адреса до завершения заказа")
    @allure.title("Полный цикл заказа такси с проверкой деталей")
    @pytest.mark.xfail(reason="Кнопка отмены не закрывает окно")
    def test_full_taxi_order_and_details(self, home_page, taxi_order_page):
        home_page.build_route(RouteData.ADDRESS_FROM, RouteData.ADDRESS_TO)
        expected_price = taxi_order_page.get_current_price()

        home_page.click_call_taxi()

        taxi_order_page.select_worker_tariff()
        taxi_order_page.set_laptop_requirement()
        taxi_order_page.submit_order()

        assert taxi_order_page.is_search_window_visible()
        assert taxi_order_page.is_timer_visible()
        assert taxi_order_page.wait_for_order_completion(), "Окно завершения заказа не появилось"

        assert taxi_order_page.is_order_completed_visible()
        assert taxi_order_page.is_driver_info_visible()
        taxi_order_page.open_details()
        actual_price = taxi_order_page.get_price_from_details()
        assert actual_price == expected_price, f"Цена изменилась! Ожидали {expected_price}, получили {actual_price}"

        taxi_order_page.check_cancel_button()
