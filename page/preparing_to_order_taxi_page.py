import time

import allure
from locators.preparing_to_order_taxi_page_locators import OPTIMUM_TAB_LOCATOR, ACTIV_TAB_LOCATOR, YOUR_TAB_LOCATOR, RESULT_TEXT_LOCATOR, \
    MOVEMENT_TYPES_LOCATOR, CALL_TAXI_BUTTON_LOCATOR, CAR_PANEL_LOCATOR, BOOK_BUTTON_LOCATOR, DRIVE_BUTTON_LOCATOR
from page.base_page import BasePage
from page.mixins.enter_waypoints import EnterWaypointsMixins


class PreparingToOrderTaxiPage(EnterWaypointsMixins, BasePage):

    @allure.step("Проверка смены активного таба и изменения данных маршрута при переходе с 'Быстрого' на 'Оптимальный'")
    def is_optimum_tab_activ_and_data_changed(self):
        fast_text = self.get_text(RESULT_TEXT_LOCATOR)
        self.click_element(OPTIMUM_TAB_LOCATOR)
        self.wait_for_element_text(ACTIV_TAB_LOCATOR, "Оптимальный")
        optimum_text = self.get_text(RESULT_TEXT_LOCATOR)
        return fast_text != optimum_text

    @allure.step("Получение атрибутов")
    def get_movement_types_classes(self):
        elements = self.wait_for_elements(MOVEMENT_TYPES_LOCATOR)
        return [element.get_attribute("class") for element in elements]

    @allure.step("При переключении на таб 'Свой' происходит смена активного таба и становятся активны типы передвижения")
    def is_your_tab_activ_and_movement_types_activ(self):
        self.click_element(YOUR_TAB_LOCATOR)
        self.wait_for_element_text(ACTIV_TAB_LOCATOR, "Свой")
        classes = self.get_movement_types_classes()
        disabled = [cl for cl in classes if "disabled" in cl]
        return disabled

    @allure.step("Проверка активности кнопки 'Вызвать такси'")
    def is_call_taxi_button_active(self):
        self.click_element(CALL_TAXI_BUTTON_LOCATOR)
        return self.check_displaying_of_element(CAR_PANEL_LOCATOR)

    @allure.step("Проверка активности кнопки 'Забронировать'")
    def is_book_button_active(self):
        self.click_element(YOUR_TAB_LOCATOR)
        self.click_element(DRIVE_BUTTON_LOCATOR)
        self.click_element(BOOK_BUTTON_LOCATOR)
        return self.check_displaying_of_element(CAR_PANEL_LOCATOR)
