import allure
from data.test_data import RouteData


@allure.epic("Яндекс Маршруты")
@allure.feature("Подготовка к заказу такси")
class TestTaxiPreparation:
    @allure.story("Переключение видов маршрута")
    @allure.title("При переключении между Оптимальный и Быстрый меняется активный таб и стоимость маршрута")
    def test_route_tabs_switch_and_route_info_is_recalculated(self, home_page):
        home_page.build_route(RouteData.ADDRESS_FROM, RouteData.ADDRESS_TO)
        home_page.select_route_tab("Оптимальный")
        optimal_tab = home_page.get_active_route_tab_name()
        optimal_price = home_page.get_route_price_text()
        optimal_duration = home_page.get_route_duration_text()

        home_page.select_route_tab("Быстрый")
        fast_tab = home_page.get_active_route_tab_name()
        fast_price = home_page.get_route_price_text()
        fast_duration = home_page.get_route_duration_text()

        assert optimal_tab != fast_tab
        assert (optimal_price, optimal_duration) != (fast_price, fast_duration)

    @allure.story("Свой маршрут")
    @allure.title("Во вкладке Свой доступны типы передвижения")
    def test_custom_route_tab_activates_movement_types(self, home_page):
        home_page.build_route(RouteData.ADDRESS_FROM, RouteData.ADDRESS_TO)
        home_page.select_route_tab("Свой")

        assert home_page.get_active_route_tab_name() == "Свой"
        assert home_page.is_movement_selection_visible()

    @allure.story("Быстрый маршрут")
    @allure.title("Для быстрого маршрута доступна кнопка вызова такси")
    def test_call_taxi_button_is_active_for_fast_route(self, home_page):
        home_page.build_route(RouteData.ADDRESS_FROM, RouteData.ADDRESS_TO)
        home_page.select_route_tab("Быстрый")

        assert home_page.is_call_taxi_button_clickable()

    @allure.story("Маршрут Драйв")
    @allure.title("Для своего маршрута с типом Драйв доступна кнопка бронирования")
    def test_book_drive_button_is_active_for_drive_type(self, home_page):
        home_page.build_route(RouteData.ADDRESS_FROM, RouteData.ADDRESS_TO)
        home_page.select_route_tab("Свой")
        home_page.select_movement_type("Драйв")

        assert home_page.is_book_drive_button_clickable()
