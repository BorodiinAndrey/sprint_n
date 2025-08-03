import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class BasePage:

    def __init__(self, driver, timeout=40):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout=timeout)

    @allure.step("Клик на элемент")
    def click_element(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    @allure.step("Ввести текст в поле")
    def enter_text(self, locator, text):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.send_keys(text)

    @allure.step("Проверка отображения элемента")
    def check_displaying_of_element(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.is_displayed()

    @allure.step("Проверка отображения элементов из списка")
    def check_displaying_of_elements(self, locator, index):
        elements = self.wait.until(EC.visibility_of_all_elements_located(locator))
        return elements[index].is_displayed()

    @allure.step("Получение текста")
    def get_text(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text

    @allure.step("Ожидание появления элемента")
    def wait_for_element(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    @allure.step("Ожидание появления списка элементов")
    def wait_for_elements(self, locator, index=None):
        return self.wait.until(EC.visibility_of_all_elements_located(locator))

    @allure.step("Ожидание появления текста в элементе")
    def wait_for_element_text(self, locator, text):
        return self.wait.until(EC.text_to_be_present_in_element(locator, text))

    @allure.step("Ожидание отсутствия элемента")
    def wait_not_for_element(self, locator):
        return self.wait.until_not(EC.visibility_of_element_located(locator))
