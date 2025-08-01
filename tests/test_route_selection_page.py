import allure
from page.route_selection_page import RouteSelectionPage


@allure.feature("Тесты на отрисовку блока с выбором маршрута")
class TestRouteSelectionPage:

    @allure.title("Проверка отображения блока с выбором маршрута под выбором адресов")
    def test_checking_display_block_route_selection(self, driver):
        pages = RouteSelectionPage(driver)

        pages.enter_waypoints()
        assert pages.is_block_route_selection_displayed()
