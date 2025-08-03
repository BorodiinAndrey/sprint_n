import allure
from conftest import driver
from page.preparing_to_order_taxi_page import PreparingToOrderTaxiPage


@allure.feature("Тесты на подготовку к заказу такси")
class TestPreparingToOrderTaxiPage:

    @allure.title("Проверка переключения на таб 'Оптимальный'")
    def test_switch_to_optimum_tab(self, driver):
        pages = PreparingToOrderTaxiPage(driver)

        pages.enter_waypoints()
        assert pages.is_optimum_tab_activ_and_data_changed()

    @allure.title("Проверка переключения на таб 'Свой'")
    def test_switch_to_your_tab(self, driver):
        pages = PreparingToOrderTaxiPage(driver)

        pages.enter_waypoints()
        assert not pages.is_your_tab_activ_and_movement_types_activ()

    @allure.title("Проверка, что кнопка 'Вызвать такси' активна в тарифе 'Быстрый'")
    def test_checking_call_taxi_button_active(self, driver):
        pages = PreparingToOrderTaxiPage(driver)

        pages.enter_waypoints()
        assert pages.is_call_taxi_button_active()

    @allure.title("Проверка, что кнопка 'Забронировать' активна в тарифе 'Свой'")
    def test_checking_book_button_active(self, driver):
        pages = PreparingToOrderTaxiPage(driver)

        pages.enter_waypoints()
        assert pages.is_book_button_active()
