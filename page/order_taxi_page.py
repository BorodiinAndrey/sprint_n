import allure
from data.order_taxi_page_data import TARIFF_NAMES_TEXT
from locators.base_page_locators import CALL_TAXI_BUTTON_LOCATOR
from locators.order_taxi_page_locators import TARIFF_NAMES_LOCATORS, TARIFF_CARD_LOCATORS
from page.base_page import BasePage
from page.mixins.enter_waypoints import EnterWaypointsMixins


class OrderTaxiPage(EnterWaypointsMixins, BasePage):

    @allure.step("Проверка соответствия списка тарифов и что один из тарифов активный")
    def is_tariff_list_correct_and_one_active(self):
        self.click_element(CALL_TAXI_BUTTON_LOCATOR)
        names_elements = self.wait_for_elements(TARIFF_NAMES_LOCATORS)
        cards_elements = self.wait_for_elements(TARIFF_CARD_LOCATORS)
        tariff_names = [name_element.text for name_element in names_elements]
        activ_cards = [card_element for card_element in cards_elements if "active" in card_element.get_attribute("class")]

        return tariff_names == TARIFF_NAMES_TEXT and len(activ_cards) == 1
