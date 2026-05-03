import allure

from data.test_data import RouteData
from locators.home_page_locators import HomePageLocators
from pages.base_page import BasePage


class HomePage(BasePage):
    @allure.step("Открыть главную страницу сервиса")
    def open_home_page(self):
        self.open(self.get_base_url(RouteData.BASE_URL))

    @allure.step("Построить маршрут из '{address_from}' в '{address_to}'")
    def build_route(self, address_from, address_to):
        self.type_text(HomePageLocators.FROM_INPUT, address_from)
        self.type_text(HomePageLocators.TO_INPUT, address_to)

    @allure.step("Получить количество точек маршрута на карте")
    def get_route_points_count(self):
        return len(self.find_elements(HomePageLocators.ROUTE_POINTS))

    @allure.step("Выбрать таб маршрута '{tab_name}'")
    def select_route_tab(self, tab_name):
        tabs = {
            "Оптимальный": HomePageLocators.OPTIMAL_TAB,
            "Быстрый": HomePageLocators.FAST_TAB,
            "Свой": HomePageLocators.CUSTOM_TAB,
        }
        self.click(tabs[tab_name])

    @allure.step("Выбрать таб 'Оптимальный'")
    def select_optimal_tab(self):
        self.select_route_tab("Оптимальный")

    @allure.step("Выбрать таб 'Быстрый'")
    def select_fast_tab(self):
        self.select_route_tab("Быстрый")

    @allure.step("Выбрать таб 'Свой'")
    def select_custom_tab(self):
        self.select_route_tab("Свой")

    @allure.step("Выбрать тип передвижения 'Драйв'")
    def select_drive_type(self):
        self.select_movement_type("Драйв")

    @allure.step("Выбрать тип передвижения 'Авто'")
    def select_auto_type(self):
        self.select_movement_type("Авто")

    @allure.step("Получить название активного таба маршрута")
    def get_active_route_tab_name(self):
        return self.get_text(HomePageLocators.ACTIVE_TAB)

    @allure.step("Получить стоимость маршрута")
    def get_route_price_text(self):
        return self.get_text(HomePageLocators.ROUTE_PRICE)

    @allure.step("Получить время маршрута")
    def get_route_duration_text(self):
        return self.get_text(HomePageLocators.ROUTE_DURATION)

    @allure.step("Выбрать тип передвижения '{movement_name}'")
    def select_movement_type(self, movement_name):
        name_map = {"Авто": "car", "Драйв": "drive", "Машина": "car"}
        tech_name = name_map.get(movement_name)
        if not tech_name:
            raise ValueError(f"Неизвестный тип транспорта: {movement_name}")

        locator = HomePageLocators.get_movement_locator(tech_name)

        self.action_click(locator)
        self.wait_for_visible(HomePageLocators.get_active_locator(tech_name), timeout=10)

    @allure.step("Проверить, что кнопка вызова такси активна")
    def is_call_taxi_button_clickable(self):
        return self.is_clickable(HomePageLocators.CALL_TAXI_BUTTON)

    @allure.step("Нажать кнопку вызова такси")
    def click_call_taxi(self):
        self.click(HomePageLocators.CALL_TAXI_BUTTON)

    @allure.step("Проверить, что кнопка бронирования драйва активна")
    def is_book_drive_button_clickable(self):
        try:
            return self.wait_for_visible(HomePageLocators.BOOK_DRIVE_BUTTON, timeout=10) is not None
        except Exception:
            return False

    @allure.step("Проверить, что выбор типов передвижения отображается")
    def is_movement_selection_visible(self):
        try:
            return self.wait_for_visible(HomePageLocators.TYPES_CONTAINER, timeout=10) is not None
        except Exception:
            return False
