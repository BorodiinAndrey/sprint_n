import allure
import pytest
from data.order_taxi_page_data import TARIFF_DESCRIPTION_PARAMS, FIELD_PARAMS
from page.order_taxi_page import OrderTaxiPage


@allure.feature("Тесты на заказ такси")
class TestOrderTaxiPage:

    @allure.title("Проверка, что открывается форма заказа со всеми 6 тарифами по ТЗ, один из них активный")
    def test_checking_open_order_panel_with_six_tariff_and_one_active(self, driver):
        pages = OrderTaxiPage(driver)

        pages.enter_waypoints()
        assert pages.is_tariff_list_correct_and_one_active()

    @allure.title("Проверка, что описание тарифа 'Рабочий' соответствует ТЗ")
    @pytest.mark.parametrize("locator, description", TARIFF_DESCRIPTION_PARAMS)
    def test_checking_tariff_description(self, driver, locator, description):
        pages = OrderTaxiPage(driver)

        pages.enter_waypoints()
        assert pages.is_description_tariff_true(locator, description)

    @allure.title("Проверка, что под тарифами отображается блок с полями")
    @pytest.mark.parametrize("locator", FIELD_PARAMS)
    def test_checking_fields_displaying_under_tariff(self, driver, locator):
        pages = OrderTaxiPage(driver)

        pages.enter_waypoints()
        assert pages.is_field_displaying(locator)
