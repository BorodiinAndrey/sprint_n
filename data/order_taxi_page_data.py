import pytest
from locators.order_taxi_page_locators import SLEEPY_TARIFF_LOCATOR, VACATION_TARIFF_LOCATOR, TALKACTIVE_TARIFF_LOCATOR, COMFORTING_TARIFF_LOCATOR, \
    GLOSSY_TARIFF_LOCATOR, ORDER_REQUIREMENTS_LOCATOR, COMMENT_TO_DRIVER_FIELD_LOCATOR, PAYMENT_METHOD_FIELD_LOCATOR, PHONE_FIELD_LOCATOR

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
        SLEEPY_TARIFF_LOCATOR,
        SLEEPY_TARIFF_DESCRIPTION,
        marks=pytest.mark.xfail(reason="Баг: описание «Сонный» не соответствует ТЗ"),
    ),
    (VACATION_TARIFF_LOCATOR, VACATION_TARIFF_DESCRIPTION),
    pytest.param(
        TALKACTIVE_TARIFF_LOCATOR,
        TALKACTIVE_TARIFF_DESCRIPTION,
        marks=pytest.mark.xfail(reason="Баг: описание «Разговорчивый» не соответствует ТЗ"),
    ),
    (COMFORTING_TARIFF_LOCATOR, COMFORTING_TARIFF_DESCRIPTION),
    (GLOSSY_TARIFF_LOCATOR , GLOSSY_TARIFF_DESCRIPTION)
]

FIELD_PARAMS = [
    PHONE_FIELD_LOCATOR,
    PAYMENT_METHOD_FIELD_LOCATOR,
    COMMENT_TO_DRIVER_FIELD_LOCATOR,
    ORDER_REQUIREMENTS_LOCATOR
]
