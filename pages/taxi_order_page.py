import allure
import re
from data.test_data import RouteData
from locators.home_page_locators import HomePageLocators
from locators.taxi_order_page_locators import TaxiOrderPageLocators
from pages.base_page import BasePage


class TaxiOrderPage(BasePage):
    @allure.step("Открыть форму заказа такси")
    def open_taxi_order_form(self, home_page):
        home_page.build_route(RouteData.ADDRESS_FROM, RouteData.ADDRESS_TO)
        home_page.select_route_tab("Быстрый")
        home_page.click_call_taxi()

    @allure.step("Проверить, что форма заказа такси открыта")
    def is_order_form_visible(self):
        try:
            return self.wait_for_visible(TaxiOrderPageLocators.ORDER_FORM).is_displayed()
        except Exception:
            return False

    @allure.step("Получить количество карточек тарифов")
    def get_tariff_count(self):
        self.wait_for_visible(TaxiOrderPageLocators.TARIFF_CARDS)
        return len(self.find_elements(TaxiOrderPageLocators.TARIFF_CARDS))

    @allure.step("Проверить, что активный тариф существует")
    def has_active_tariff(self):
        return self.is_visible(TaxiOrderPageLocators.ACTIVE_TARIFF_CARD)

    @allure.step("Навести курсор на иконку описания тарифа '{tariff_name}'")
    def hover_tariff_info_icon(self, tariff_name):
        tariff_card_locator = TaxiOrderPageLocators.get_tariff_card(tariff_name)
        self.wait_for_visible(tariff_card_locator).click()

        icon_locator = TaxiOrderPageLocators.get_tariff_info_icon(tariff_name)
        icon_element = self.wait_for_visible(icon_locator)
        self.hover(icon_element)

    @allure.step("Получить текст всплывающей подсказки тарифа")
    def get_tariff_tooltip_text(self):
        tooltip = self.wait_for_visible_text(TaxiOrderPageLocators.TOOLTIP_DESCRIPTION, timeout=20)
        return tooltip.text

    @allure.step("Проверить наличие полей заказа")
    def are_order_fields_visible(self):
        self.wait_for_visible(TaxiOrderPageLocators.PHONE_FIELD)
        return all(
            [
                self.is_visible(TaxiOrderPageLocators.PHONE_FIELD),
                self.is_visible(TaxiOrderPageLocators.PAYMENT_FIELD),
                self.is_visible(TaxiOrderPageLocators.COMMENT_FIELD),
                self.is_visible(TaxiOrderPageLocators.REQUIREMENTS_BLOCK),
            ]
        )

    @allure.step("Выбрать тариф '{tariff_name}'")
    def select_tariff(self, tariff_name):
        locator = self.format_locator(
            TaxiOrderPageLocators.TARIFF_BY_NAME,
            name=tariff_name,
        )
        self.click(locator)

    @allure.step("Включить чекбокс 'Столик для ноутбука'")
    def set_laptop_requirement(self):
        self.click(TaxiOrderPageLocators.REQUIREMENTS_BLOCK)
        self.js_click(TaxiOrderPageLocators.LAPTOP_TABLE_CHECKBOX)

    def get_current_price(self):
        full_text = self.wait_for_visible(HomePageLocators.ROUTE_PRICE).text
        price_only = re.findall(r"\d+", full_text)
        return int(price_only[0])

    def get_price_from_details(self):
        full_text = self.wait_for_visible(TaxiOrderPageLocators.PRICE_IN_DETAILS).text
        price_only = re.sub(r"\D", "", full_text)
        return int(price_only)

    def is_order_window_closed(self, timeout=10):
        return self.wait_for_invisible(TaxiOrderPageLocators.ORDER_WINDOW_CONTAINER, timeout)
