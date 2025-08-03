import pytest

from locators.order_taxi_page_locators import TariffDescriptionLocators, FieldsUnderTariffLocators, WaitingWindowLocators, OrderWindowLocators

TARIFF_NAMES_TEXT = ["Рабочий", "Сонный", "Отпускной", "Разговорчивый", "Утешительный", "Глянцевый"]
WORK_TARIFF_DESCRIPTION = "Для деловых особ, которых отвлекают"
SLEEPY_TARIFF_DESCRIPTION = "Для тех, кто не выспался"
VACATION_TARIFF_DESCRIPTION = "Если пришла пора отдохнуть"
TALKACTIVE_TARIFF_DESCRIPTION = "Если мысли не выходят из головы"
COMFORTING_TARIFF_DESCRIPTION = "Если хочется свернуться калачиком"
GLOSSY_TARIFF_DESCRIPTION = "Если нужно блистать"

TARIFF_DESCRIPTION_PARAMS = [
    (None, WORK_TARIFF_DESCRIPTION),
    pytest.param(
        TariffDescriptionLocators.SLEEPY_TARIFF_LOCATOR,
        SLEEPY_TARIFF_DESCRIPTION,
        marks=pytest.mark.xfail(reason="Баг: описание «Сонный» не соответствует ТЗ"),
    ),
    (TariffDescriptionLocators.VACATION_TARIFF_LOCATOR, VACATION_TARIFF_DESCRIPTION),
    pytest.param(
        TariffDescriptionLocators.TALKACTIVE_TARIFF_LOCATOR,
        TALKACTIVE_TARIFF_DESCRIPTION,
        marks=pytest.mark.xfail(reason="Баг: описание «Разговорчивый» не соответствует ТЗ"),
    ),
    (TariffDescriptionLocators.COMFORTING_TARIFF_LOCATOR, COMFORTING_TARIFF_DESCRIPTION),
    (TariffDescriptionLocators.GLOSSY_TARIFF_LOCATOR , GLOSSY_TARIFF_DESCRIPTION)
]

FIELD_PARAMS = [
    FieldsUnderTariffLocators.PHONE_FIELD_LOCATOR,
    FieldsUnderTariffLocators.PAYMENT_METHOD_FIELD_LOCATOR,
    FieldsUnderTariffLocators.COMMENT_TO_DRIVER_FIELD_LOCATOR,
    FieldsUnderTariffLocators.ORDER_REQUIREMENTS_LOCATOR
]

WAITING_WINDOW_PARAMS = [
    WaitingWindowLocators.TITLE_WAITING_WINDOW_LOCATOR,
    WaitingWindowLocators.TIMER_WAITING_WINDOW_LOCATOR,
    WaitingWindowLocators.CANCEL_BUTTON_WAITING_WINDOW_LOCATOR,
    WaitingWindowLocators.DETAILS_BUTTON_WAITING_WINDOW_LOCATOR
]

ORDER_WINDOW_PARAMS = [
    OrderWindowLocators.TITLE_ORDER_WINDOW_LOCATOR,
    OrderWindowLocators.NUMBER_LOCATOR,
    OrderWindowLocators.CAR_PICTURE_LOCATOR,
    OrderWindowLocators.RATING_DRIVER_LOCATOR,
    OrderWindowLocators.AVATAR_DRIVER_LOCATOR,
    OrderWindowLocators.DRIVER_NAME_LOCATOR
]
