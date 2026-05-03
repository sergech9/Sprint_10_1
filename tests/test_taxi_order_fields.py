import allure

@allure.epic("Яндекс Маршруты")
@allure.feature("Заказ тарифа Такси")
class TestTaxiOrder:

    @allure.story("Форма заказа")
    @allure.title("Под тарифами отображаются поля для оформления заказа")
    def test_order_fields_are_displayed_under_tariffs(self, home_page, taxi_order_page):
        taxi_order_page.open_taxi_order_form(home_page)
        taxi_order_page.select_worker_tariff()
        assert taxi_order_page.are_order_fields_visible(), "Поля заказа не отображаются"
