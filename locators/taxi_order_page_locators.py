from selenium.webdriver.common.by import By


class TaxiOrderPageLocators:
    ORDER_FORM = (By.CSS_SELECTOR, ".tariff-picker.shown")
    TARIFF_CARDS = (By.CLASS_NAME, "tcard")
    ACTIVE_TARIFF_CARD = (By.CSS_SELECTOR, ".tcard.active")
    TARIFF_BY_NAME = (
        By.XPATH,
        "//*[contains(@class,'tariff') or self::button or self::div][normalize-space()='{name}' or .//*[normalize-space()='{name}']]",
    )
    TOOLTIP_DESCRIPTION = (By.CLASS_NAME, "i-dPrefix")
    PHONE_FIELD = (By.XPATH, "//div[contains(text(), 'Телефон')]")
    PAYMENT_FIELD = (By.XPATH, "//div[contains(@class, 'pp-button') and .//div[text()='Способ оплаты']]")
    COMMENT_FIELD = (By.XPATH, "//label[contains(text(), 'Комментарий')]")
    REQUIREMENTS_BLOCK = (By.XPATH, "//div[@class='reqs-head' and text()='Требования к заказу']")
    LAPTOP_TABLE_CHECKBOX = (By.XPATH, "//div[text()='Столик для ноутбука']/following-sibling::div//input")
    ORDER_BUTTON = (By.XPATH, "//button[contains(@class, 'smart-button')]")
    SEARCH_WINDOW_HEADER = (By.XPATH, "//div[text()='Поиск машины']")
    TIMER = (By.CSS_SELECTOR, ".order-header-time")
    DETAILS_BUTTON = (By.XPATH, "//div[text()='Детали']/preceding-sibling::button")
    CANCEL_BUTTON = (By.CSS_SELECTOR, ".order-btn-group button img[alt='close']")
    ORDER_COMPLETED_HEADER = (By.CSS_SELECTOR, ".order-header-title")
    DRIVER_INFO_BLOCK = (By.CSS_SELECTOR, ".order-btn-group")
    PRICE_IN_DETAILS = (By.XPATH, "//div[contains(text(), 'Стоимость')]")
    ORDER_WINDOW_CONTAINER = (By.CSS_SELECTOR, ".order-body")

    @classmethod
    def get_tariff_card(cls, tariff_name):
        return By.XPATH, f"//div[contains(@class, 'tcard') and .//div[text()='{tariff_name}']]"

    @classmethod
    def get_tariff_info_icon(cls, tariff_name):
        return (
            By.XPATH,
            f"//div[text()='{tariff_name}']/ancestor::div[contains(@class, 'tcard')]//button[contains(@class, 'i-button')]",
        )
