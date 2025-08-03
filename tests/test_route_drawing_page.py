import allure
from page.route_drawing_page import RouteDrawingPage


@allure.feature("Тесты на отрисовку маршрута")
class TestRouteDrawingPage:

    @allure.title("Проверка отображения двух точек начала и конца маршрута")
    def test_checking_display_two_route_points(self, driver):
        pages = RouteDrawingPage(driver)

        pages.enter_waypoints()
        assert pages.is_waypoint_from_displayed() and pages.is_waypoint_to_displayed()
