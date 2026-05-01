import allure
import pytest

@allure.epic("Яндекс Маршруты")
@allure.feature("Заказ тарифа Такси")
class TestTaxiOrder:
    @allure.story("Форма заказа")
    @allure.title("Открывается форма заказа со всеми тарифами и одним активным тарифом")
    def test_taxi_order_form_contains_tariffs_and_active_tariff(self, home_page, taxi_order_page):
        taxi_order_page.open_taxi_order_form(home_page)

        assert taxi_order_page.is_order_form_visible()
        assert taxi_order_page.get_tariff_count() == 6
        assert taxi_order_page.has_active_tariff()

    @allure.story("Подсказки тарифов")
    @allure.title("При наведении на иконку тарифа отображается описание по ТЗ")
    @pytest.mark.parametrize(
        "tariff_name, expected_description",
        [
            ("Рабочий", "Для деловых особ, которых отвлекают"),
            pytest.param("Сонный", "Для тех, кто не выспался", 
                         marks=pytest.mark.xfail(reason="Баг на сайте: перепутан текст подсказки")),
            ("Отпускной", "Если пришла пора отдохнуть"),
            pytest.param("Разговорчивый", "Если мысли не выходят из головы", 
                         marks=pytest.mark.xfail(reason="Баг на сайте: перепутан текст подсказки")),
            ("Утешительный", "Если хочется свернуться калачиком"),
            ("Глянцевый", "Если нужно блистать"),
        ]
    )
    def test_tariff_tooltip_matches_specification(
        self,
        home_page,
        taxi_order_page,
        tariff_name,
        expected_description,
    ):
        taxi_order_page.open_taxi_order_form(home_page)
        taxi_order_page.hover_tariff_info_icon(tariff_name)
        
        assert taxi_order_page.get_tariff_tooltip_text() == expected_description

    @allure.story("Форма заказа")
    @allure.title("Под тарифами отображаются поля для оформления заказа")
    def test_order_fields_are_displayed_under_tariffs(self, home_page, taxi_order_page):
        taxi_order_page.open_taxi_order_form(home_page)
        taxi_order_page.select_tariff("Рабочий") 
        
        assert taxi_order_page.are_order_fields_visible()

