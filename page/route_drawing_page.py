import allure
from data.route_drawing_page_data import FROM_FIELD, TO_FIELD
from locators.route_drawing_page_locators import FROM_FIELD_LOCATOR, TO_FIELD_LOCATOR, WAYPOINT_LOCATOR
from page.base_page import BasePage


class RouteDrawingPage(BasePage):

    @allure.step("Ввод точек маршрута")
    def enter_waypoints(self):
        self.enter_text(FROM_FIELD_LOCATOR, FROM_FIELD)
        self.enter_text(TO_FIELD_LOCATOR, TO_FIELD)

    @allure.step("Проверка отображения точки маршрута 'Откуда'")
    def is_waypoint_from_displayed(self):
        return self.check_displaying_of_elements(WAYPOINT_LOCATOR, 0)

    @allure.step("Проверка отображения точки маршрута 'Куда'")
    def is_waypoint_to_displayed(self):
        return self.check_displaying_of_elements(WAYPOINT_LOCATOR, 1)
