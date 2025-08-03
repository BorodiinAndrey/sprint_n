import allure
from locators.route_drawing_page_locators import WAYPOINT_LOCATOR
from page.base_page import BasePage
from page.mixins.enter_waypoints import EnterWaypointsMixins


class RouteDrawingPage(EnterWaypointsMixins, BasePage):

    @allure.step("Проверка отображения точки маршрута 'Откуда'")
    def is_waypoint_from_displayed(self):
        return self.check_displaying_of_elements(WAYPOINT_LOCATOR, 0)

    @allure.step("Проверка отображения точки маршрута 'Куда'")
    def is_waypoint_to_displayed(self):
        return self.check_displaying_of_elements(WAYPOINT_LOCATOR, 1)
