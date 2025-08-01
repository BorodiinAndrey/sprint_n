import allure
from locators.route_selection_page_locators import BLOCK_ROUTE_SELECTION_LOCATOR
from page.base_page import BasePage
from page.mixins.enter_waypoints import EnterWaypointsMixins


class RouteSelectionPage(EnterWaypointsMixins, BasePage):

    @allure.step("Проверка отображения блока с выбором маршрута")
    def is_block_route_selection_displayed(self):
        return self.check_displaying_of_element(BLOCK_ROUTE_SELECTION_LOCATOR)