import allure
from selenium.webdriver import ActionChains
from data.order_taxi_page_data import TARIFF_NAMES_TEXT
from locators.base_page_locators import CALL_TAXI_BUTTON_LOCATOR
from locators.order_taxi_page_locators import TARIFF_NAMES_LOCATORS, TARIFF_CARD_LOCATORS, ICON_LOCATOR, MODAL_WINDOW_LOCATOR, TOGGLE_BUTTON_LOCATOR, \
    CHECKBOX_LOCATOR, ENTER_NUMBER_AND_ORDER_TAXI_BUTTON_LOCATOR
from page.base_page import BasePage
from page.mixins.enter_waypoints import EnterWaypointsMixins


class OrderTaxiPage(EnterWaypointsMixins, BasePage):

    @allure.step("Нажатие на кнопку 'Вызов такси'")
    def click_to_call_taxi(self):
        self.click_element(CALL_TAXI_BUTTON_LOCATOR)

    @allure.step("Проверка соответствия списка тарифов и что один из тарифов активный")
    def is_tariff_list_correct_and_one_active(self):
        self.click_to_call_taxi()
        names_elements = self.wait_for_elements(TARIFF_NAMES_LOCATORS)
        cards_elements = self.wait_for_elements(TARIFF_CARD_LOCATORS)
        tariff_names = [name_element.text for name_element in names_elements]
        activ_cards = [card_element for card_element in cards_elements if "active" in card_element.get_attribute("class")]
        return tariff_names == TARIFF_NAMES_TEXT and len(activ_cards) == 1

    @allure.step("Проверка соответствия описания тарифа")
    def is_description_tariff_true(self, locator=None, description=None):
        self.click_to_call_taxi()
        if locator:
            self.click_element(locator)

        icon = self.wait_for_element(ICON_LOCATOR)
        ActionChains(self.driver).move_to_element(icon).perform()
        modal_window = self.wait_for_element(MODAL_WINDOW_LOCATOR)
        return description in modal_window.text

    @allure.step("Проверка отображения поля")
    def is_field_displaying(self, locator):
        self.click_to_call_taxi()
        return self.check_displaying_of_element(locator)

    @allure.step("Проверка отображения элементов окна ожидания такси")
    def is_elements_in_waiting_window_displaying(self, locator):
        self.click_to_call_taxi()
        self.click_element(TOGGLE_BUTTON_LOCATOR)
        self.click_element(CHECKBOX_LOCATOR)
        self.click_element(ENTER_NUMBER_AND_ORDER_TAXI_BUTTON_LOCATOR)

        return self.check_displaying_of_element(locator)
