from selenium.webdriver.common.by import By


class HomePageLocators:
    FROM_INPUT = (By.XPATH, "//div[label[text()='Откуда']]//input")
    TO_INPUT = (By.XPATH, "//div[label[text()='Куда']]/input")
    ROUTE_POINTS = (By.CSS_SELECTOR, ".ymaps-2-1-79-route-pin")
    OPTIMAL_TAB = (By.XPATH, "//div[text()='Оптимальный']")
    FAST_TAB = (By.XPATH, "//div[text()='Быстрый']")
    CUSTOM_TAB = (By.XPATH, "//div[text()='Свой']")
    ACTIVE_TAB = (By.XPATH, "//div[@class='modes-container']//div[contains(@class, 'active')]")
    ROUTE_PRICE = (By.CSS_SELECTOR, ".results-text .text")
    ROUTE_DURATION = (By.CSS_SELECTOR, ".results-text .duration")
    CALL_TAXI_BUTTON = (By.XPATH, "//button[text()='Вызвать такси']")
    TYPES_CONTAINER = (By.XPATH, "//div[img[contains(@src, 'car')]]/parent::div[contains(@class, 'types-container')]")
    BOOK_DRIVE_BUTTON = (By.XPATH, "//button[normalize-space()='Забронировать']")

    _MOVEMENT_TYPE_GENERIC = (
        By.XPATH,
        "//div[contains(@class, 'types-container')]//div[contains(@class, 'type') and .//img[contains(@src, '{name}')]]",
    )
    _MOVEMENT_TYPE_ACTIVE = (
        By.XPATH,
        "//div[contains(@class, 'types-container')]//div[contains(@class, 'type') and contains(@class, 'active') and .//img[contains(@src, '{name}')]]",
    )

    @classmethod
    def get_movement_locator(cls, name):
        method, path = cls._MOVEMENT_TYPE_GENERIC
        return method, path.format(name=name)

    @classmethod
    def get_active_locator(cls, name):
        method, path = cls._MOVEMENT_TYPE_ACTIVE
        return method, path.format(name=name)
