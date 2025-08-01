import allure
from data.base_data import FROM_FIELD, TO_FIELD
from page.base_page import BasePage
from locators.enter_waypoints_mixins_locators import FROM_FIELD_LOCATOR, TO_FIELD_LOCATOR


class EnterWaypointsMixins(BasePage):

    @allure.step("Ввод точек маршрута")
    def enter_waypoints(self):
        self.enter_text(FROM_FIELD_LOCATOR, FROM_FIELD)
        self.enter_text(TO_FIELD_LOCATOR, TO_FIELD)
