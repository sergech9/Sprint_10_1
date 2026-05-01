import pytest
import allure
from locators.taxi_order_page_locators import TaxiOrderPageLocators
from data.test_data import RouteData


class TestTaxiFinalOrder:

    @allure.feature("Заказ такси")
    @allure.story("Полный цикл: от ввода адреса до завершения заказа")
    @pytest.mark.xfail(reason="Кнопка отмены не закрывает окно")
    def test_full_taxi_order_and_details(self, home_page, taxi_order_page):
        home_page.build_route(RouteData.ADDRESS_FROM, RouteData.ADDRESS_TO)
        expected_price = taxi_order_page.get_current_price()

        home_page.click_call_taxi()

        taxi_order_page.select_tariff("Рабочий")
        taxi_order_page.set_laptop_requirement()
        taxi_order_page.click(TaxiOrderPageLocators.ORDER_BUTTON)

        assert taxi_order_page.is_visible(TaxiOrderPageLocators.SEARCH_WINDOW_HEADER)
        assert taxi_order_page.is_visible(TaxiOrderPageLocators.TIMER)
        assert taxi_order_page.wait_for_order_completion(), "Окно завершения заказа не появилось"

        assert taxi_order_page.is_visible(TaxiOrderPageLocators.ORDER_COMPLETED_HEADER)
        assert taxi_order_page.is_visible(TaxiOrderPageLocators.DRIVER_INFO_BLOCK)
        taxi_order_page.js_click(TaxiOrderPageLocators.DETAILS_BUTTON)
        actual_price = taxi_order_page.get_price_from_details()
        assert actual_price == expected_price, f"Цена изменилась! Ожидали {expected_price}, получили {actual_price}"

        self.check_cancel_button(taxi_order_page)

    @allure.step("Проверка кнопки отмены")
    @pytest.mark.xfail(reason="Кнопка отмены не работает")
    def check_cancel_button(self, taxi_order_page):
        taxi_order_page.click(TaxiOrderPageLocators.CANCEL_BUTTON)
        assert taxi_order_page.is_order_window_closed()
