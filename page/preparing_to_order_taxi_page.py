import allure

from locators.preparing_to_order_taxi_page_locators import FAST_COST_TEXT_LOCATOR, FAST_DURATION_TEXT_LOCATOR, OPTIMUM_COST_TEXT_LOCATOR, \
    OPTIMUM_DURATION_TEXT_LOCATOR, OPTIMUM_TAB_LOCATOR, OPTIMUM_ACTIV_TAB_LOCATOR
from page.base_page import BasePage
from page.mixins.enter_waypoints import EnterWaypointsMixins


class PreparingToOrderTaxiPage(EnterWaypointsMixins, BasePage):

    @allure.step("Получение текста в тарифе 'Быстрый'")
    def get_message_fast_tariff(self):
        fast_cost_text = self.get_text(FAST_COST_TEXT_LOCATOR)
        fast_duration_text = self.get_text(FAST_DURATION_TEXT_LOCATOR)
        return f"{fast_cost_text}{fast_duration_text}"

    @allure.step("Получение текста в тарифе 'Оптимальный'")
    def get_message_optimum_tariff(self):
        optimum_cost_text = self.get_text(OPTIMUM_COST_TEXT_LOCATOR)
        optimum_duration_text = self.get_text(OPTIMUM_DURATION_TEXT_LOCATOR)
        return f"{optimum_cost_text}{optimum_duration_text}"

    @allure.step("Переключение на таб 'Оптимальный'")
    def switch_to_optimum_tab(self):
        self.click_element(OPTIMUM_TAB_LOCATOR)
        self.wait_for_element_text(OPTIMUM_ACTIV_TAB_LOCATOR, "Оптимальный")

    @allure.step("Проверка смены активного таба и изменения данных маршрута при переходе с 'Быстрого' на 'Оптимальный'")
    def is_optimum_tab_activ_and_data_changed(self):
        fast_text = self.get_message_fast_tariff()
        self.switch_to_optimum_tab()
        active_tab = self.get_text(OPTIMUM_ACTIV_TAB_LOCATOR)
        optimum_text = self.get_message_optimum_tariff()

        tab_changed = active_tab == "Оптимальный"
        data_changed = fast_text != optimum_text

        return tab_changed and data_changed
