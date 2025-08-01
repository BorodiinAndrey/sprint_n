import allure
from conftest import driver
from page.preparing_to_order_taxi_page import PreparingToOrderTaxiPage


@allure.feature("Тесты на подготовку к заказу такси")
class TestPreparingToOrderTaxiPage:

    @allure.title("Проверка смены активного таба и пересчет времени и стоимости маршрута")
    def test_change_active_tab_and_change_route_cost(self, driver):
        pages = PreparingToOrderTaxiPage(driver)

        pages.enter_waypoints()
        assert pages.is_optimum_tab_activ_and_data_changed()
