import re
import allure
from selenium.webdriver import ActionChains
from data.order_taxi_page_data import TARIFF_NAMES_TEXT
from locators.base_page_locators import CALL_TAXI_BUTTON_LOCATOR
from locators.order_taxi_page_locators import TariffLocators, TariffDescriptionLocators, FieldsUnderTariffLocators, WaitingWindowLocators, \
    OrderWindowLocators, TaxiCostLocators, ForCheckingCancelingLocators
from page.base_page import BasePage
from page.mixins.enter_waypoints import EnterWaypointsMixins
from selenium.common.exceptions import TimeoutException


class OrderTaxiPage(EnterWaypointsMixins, BasePage):

    @allure.step("Нажатие на кнопку 'Вызов такси'")
    def click_to_call_taxi(self):
        self.click_element(CALL_TAXI_BUTTON_LOCATOR)

    @allure.step("Проверка соответствия списка тарифов и что один из тарифов активный")
    def is_tariff_list_correct_and_one_active(self):
        self.click_to_call_taxi()
        names_elements = self.wait_for_elements(TariffLocators.TARIFF_NAMES_LOCATORS)
        cards_elements = self.wait_for_elements(TariffLocators.TARIFF_CARD_LOCATORS)
        tariff_names = [name_element.text for name_element in names_elements]
        activ_cards = [card_element for card_element in cards_elements if "active" in card_element.get_attribute("class")]
        return tariff_names == TARIFF_NAMES_TEXT and len(activ_cards) == 1

    @allure.step("Проверка соответствия описания тарифа")
    def is_description_tariff_true(self, locator=None, description=None):
        self.click_to_call_taxi()
        if locator:
            self.click_element(locator)

        icon = self.wait_for_element(TariffDescriptionLocators.ICON_LOCATOR)
        ActionChains(self.driver).move_to_element(icon).perform()
        modal_window = self.wait_for_element(TariffDescriptionLocators.MODAL_WINDOW_LOCATOR)
        return description in modal_window.text

    @allure.step("Проверка отображения поля")
    def is_field_displaying(self, locator):
        self.click_to_call_taxi()
        return self.check_displaying_of_element(locator)

    @allure.step("Отображение окна ожидания такси")
    def display_waiting_window(self):
        self.click_to_call_taxi()
        self.click_element(FieldsUnderTariffLocators.TOGGLE_BUTTON_LOCATOR)
        self.click_element(FieldsUnderTariffLocators.CHECKBOX_LOCATOR)
        self.click_element(FieldsUnderTariffLocators.ENTER_NUMBER_AND_ORDER_TAXI_BUTTON_LOCATOR)

    @allure.step("Проверка отображения элементов окна ожидания такси")
    def is_elements_in_waiting_window_displaying(self, locator):
        self.display_waiting_window()
        return self.check_displaying_of_element(locator)

    @allure.step("Проверка отображения элементов окна совершенного заказа")
    def is_elements_in_order_window_displaying(self, locator):
        self.display_waiting_window()
        self.wait_for_element(OrderWindowLocators.NUMBER_LOCATOR)
        return self.check_displaying_of_element(locator)

    @allure.step("Проверка что информации о стоимости такси совпадает")
    def is_the_same_info_about_taxi_cost(self):
        tariff_text = self.get_text(TaxiCostLocators.TARIFF_COST_LOCATOR)
        self.click_to_call_taxi()
        self.click_element(FieldsUnderTariffLocators.ENTER_NUMBER_AND_ORDER_TAXI_BUTTON_LOCATOR)
        self.click_element(WaitingWindowLocators.DETAILS_BUTTON_LOCATOR)
        detail_text = self.get_text(TaxiCostLocators.DETAIL_COST_LOCATOR)

        tariff_amount = re.search(r"\d+", tariff_text).group()
        details_amount = re.search(r"\d+", detail_text).group()

        return tariff_amount == details_amount

    @allure.step("Проверка что после нажатия 'Отмена' окно закрывается")
    def is_window_closed_after_cancel(self):
        self.click_to_call_taxi()
        self.click_element(FieldsUnderTariffLocators.ENTER_NUMBER_AND_ORDER_TAXI_BUTTON_LOCATOR)
        self.click_element(WaitingWindowLocators.CANCEL_BUTTON_LOCATOR)

        try:
            self.wait_not_for_element(ForCheckingCancelingLocators.WINDOW_LOCATOR)
            return True
        except TimeoutException:
            return False
