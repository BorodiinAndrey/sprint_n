import allure
from page.route_selection_page import RouteSelectionPage


@allure.feature("Тесты на отрисовку блока с выбором маршрута")
class TestRouteSelectionPage:

    @allure.title("Проверка отображения блока с выбором маршрута под выбором адресов")
    def test_checking_display_block_route_selection(self, driver):
        pages = RouteSelectionPage(driver)

        pages.enter_waypoints()
        assert pages.is_block_route_selection_displayed()

    @allure.title("Проверка отображения текста 'Авто Бесплатно. В пути 0 мин.'")
    def test_checking_zero_route_message_shown(self, driver):
        pages = RouteSelectionPage(driver)

        pages.enter_same_waypoints()
        assert pages.is_block_route_selection_displayed() and pages.is_zero_route_message_shown()

    @allure.title("Проверка подготовки к заказу такси")
    def test_checking_preparing_to_order_taxi(self, driver):
        pages = RouteSelectionPage(driver)

        pages.enter_waypoints()
        assert pages.is_block_route_selection_displayed() and pages.is_preparing_to_order_taxi_message_shown()
