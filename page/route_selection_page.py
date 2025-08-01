import allure
from data.base_data import FROM_FIELD
from data.route_selection_page_data import FREE_AUTO_TEXT, DURATION_FREE_TEXT, TAXI_COST_TEXT, DURATION_COST_TEXT
from locators.route_selection_page_locators import BLOCK_ROUTE_SELECTION_LOCATOR, FREE_AUTO_TEXT_LOCATOR, DURATION_FREE_TEXT_LOCATOR, \
    TAXI_COST_TEXT_LOCATOR, DURATION_COST_TEXT_LOCATOR
from locators.enter_waypoints_mixins_locators import FROM_FIELD_LOCATOR, TO_FIELD_LOCATOR
from page.base_page import BasePage
from page.mixins.enter_waypoints import EnterWaypointsMixins


class RouteSelectionPage(EnterWaypointsMixins, BasePage):

    @allure.step("Проверка отображения блока с выбором маршрута")
    def is_block_route_selection_displayed(self):
        return self.check_displaying_of_element(BLOCK_ROUTE_SELECTION_LOCATOR)

    @allure.step("Ввод точек маршрута")
    def enter_same_waypoints(self):
        self.enter_text(FROM_FIELD_LOCATOR, FROM_FIELD)
        self.enter_text(TO_FIELD_LOCATOR, FROM_FIELD)

    @allure.step("Проверка текста под блоком с выбором маршрута c одним адресом")
    def is_zero_route_message_shown(self):
        return self.get_text(FREE_AUTO_TEXT_LOCATOR) == FREE_AUTO_TEXT and self.get_text(DURATION_FREE_TEXT_LOCATOR) == DURATION_FREE_TEXT

    @allure.step("Проверка текста под блоком с выбором маршрута c разными адресами")
    def is_preparing_to_order_taxi_message_shown(self):
        return self.get_text(TAXI_COST_TEXT_LOCATOR) == TAXI_COST_TEXT and self.get_text(DURATION_COST_TEXT_LOCATOR) == DURATION_COST_TEXT
