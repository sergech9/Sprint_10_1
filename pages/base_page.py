import os
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url):
        self.driver.get(url)

    def get_base_url(self, default_url):
        return os.getenv("BASE_URL", default_url)

    def find_element(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_elements(self, locator):
        return self.wait.until(lambda d: d.find_elements(*locator))

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def js_click(self, locator):
        element = self.wait_for_visible(locator)
        self.driver.execute_script("arguments[0].click();", element)

    def action_click(self, locator):
        element = self.wait_for_visible(locator)
        actions = ActionChains(self.driver)
        actions.move_to_element(element).click().perform()    

    def type_text(self, locator, text):
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        return self.find_element(locator).text

    def is_visible(self, locator):
        try:
            self.find_element(locator)
            return True
        except Exception:
            return False

    def is_clickable(self, locator):
        try:
            self.wait.until(EC.element_to_be_clickable(locator))
            return True
        except Exception:
            return False

    def wait_for_visible(self, locator, timeout=None):
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        return wait.until(
            lambda driver: next(
                (element for element in driver.find_elements(*locator) if element.is_displayed()),
                False,
            )
        )

    def wait_for_visible_text(self, locator, timeout=None):
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        return wait.until(
            lambda driver: next(
                (
                    element
                    for element in driver.find_elements(*locator)
                    if element.is_displayed() and element.text
                ),
                False,
            )
        )

    def wait_for_invisible(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.invisibility_of_element_located(locator)
        )

    def hover(self, element):
        ActionChains(self.driver).move_to_element(element).perform()

    def format_locator(self, locator_template, **kwargs):
        strategy, value = locator_template
        return strategy, value.format(**kwargs)
