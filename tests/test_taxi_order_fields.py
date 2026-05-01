import allure
from locators.taxi_order_page_locators import TaxiOrderPageLocators


@allure.epic("Яндекс Маршруты")
@allure.feature("Заказ тарифа Такси")
class TestTaxiOrder:

    @allure.story("Форма заказа")
    @allure.title("Под тарифами отображаются поля для оформления заказа")
    def test_order_fields_are_displayed_under_tariffs(self, home_page, taxi_order_page):
        taxi_order_page.open_taxi_order_form(home_page)
        taxi_order_page.select_tariff("Рабочий")
        assert taxi_order_page.is_visible(TaxiOrderPageLocators.PHONE_FIELD), "Поле 'Телефон' не отображается"
        assert taxi_order_page.is_visible(TaxiOrderPageLocators.PAYMENT_FIELD), "Поле 'Способ оплаты' не отображается"
        assert taxi_order_page.is_visible(TaxiOrderPageLocators.COMMENT_FIELD), "Поле 'Комментарий' не отображается"
        assert taxi_order_page.is_visible(TaxiOrderPageLocators.REQUIREMENTS_BLOCK), "Блок 'Требования' не отображается"
