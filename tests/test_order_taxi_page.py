import allure
from page.order_taxi_page import OrderTaxiPage


@allure.feature("Тесты на заказ такси")
class TestOrderTaxiPage():

    @allure.title("Провека, что открывается форма заказа со всеми 6 тарифами по ТЗ, один из них активный")
    def test_checking_open_order_panel_with_six_tariff_and_one_active(self, driver):
        pages = OrderTaxiPage(driver)

        pages.enter_waypoints()
        assert pages.is_tariff_list_correct_and_one_active()
