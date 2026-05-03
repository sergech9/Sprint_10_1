import allure
from data.test_data import RouteData

@allure.epic("Яндекс Маршруты")
@allure.feature("Отрисовка маршрута")
class TestRouteRendering:
    @allure.story("Построение маршрута по разным адресам")
    @allure.title("На карте отображаются две точки после ввода разных адресов")
    def test_route_points_are_displayed_for_two_different_addresses(self, home_page):
        home_page.build_route(RouteData.ADDRESS_FROM, RouteData.ADDRESS_TO)
        assert home_page.get_route_points_count() == 2
