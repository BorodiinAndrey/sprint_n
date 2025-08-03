from selenium.webdriver.common.by import By


class TariffLocators:
    TARIFF_NAMES_LOCATORS = [By.XPATH, "//div[@class='tariff-cards']//div[contains(@class,'tcard-title')]"]
    TARIFF_CARD_LOCATORS = [By.XPATH, "//div[@class='tariff-cards']//div[contains(@class,'tcard')]"]

class TariffDescriptionLocators:
    ICON_LOCATOR = [By.XPATH, "//div[@class='tcard active']//button[@customclass='tcard-i']"]
    MODAL_WINDOW_LOCATOR = [By.XPATH, "//div[@class='tcard active']//div[@class='i-floating']"]
    SLEEPY_TARIFF_LOCATOR = [By.XPATH, "//div[@class='tcard']//div[text()='Сонный']"]
    VACATION_TARIFF_LOCATOR = [By.XPATH, "//div[@class='tcard']//div[text()='Отпускной']"]
    TALKACTIVE_TARIFF_LOCATOR = [By.XPATH, "//div[@class='tcard']//div[text()='Разговорчивый']"]
    COMFORTING_TARIFF_LOCATOR = [By.XPATH, "//div[@class='tcard']//div[text()='Утешительный']"]
    GLOSSY_TARIFF_LOCATOR = [By.XPATH, "//div[@class='tcard']//div[text()='Глянцевый']"]

class FieldsUnderTariffLocators:
    PHONE_FIELD_LOCATOR = [By.XPATH, "//div[@class='np-text']"]
    PAYMENT_METHOD_FIELD_LOCATOR = [By.XPATH, "//div[@class='pp-text']"]
    COMMENT_TO_DRIVER_FIELD_LOCATOR = [By.XPATH, "//div[@class='input-container']//label[text()='Комментарий водителю...']"]
    ORDER_REQUIREMENTS_LOCATOR = [By.XPATH, "//div[text()='Требования к заказу']"]
    TOGGLE_BUTTON_LOCATOR = [By.XPATH, "//div[@class='reqs-arrow']"]
    CHECKBOX_LOCATOR = [By.XPATH, "//span[@class='slider round']"]
    ENTER_NUMBER_AND_ORDER_TAXI_BUTTON_LOCATOR = [By.XPATH, "//button[@class='smart-button']"]

class WaitingWindowLocators:
    TITLE_WAITING_WINDOW_LOCATOR = [By.XPATH, "//div[text()='Поиск машины']"]
    TIMER_WAITING_WINDOW_LOCATOR = [By.XPATH, "//div[@class='order-header-time']"]
    CANCEL_BUTTON_LOCATOR = [By.XPATH, "//button[@class='order-button']//img[@src='/static/media/plus.d25b8941.svg']"]
    DETAILS_BUTTON_LOCATOR = [By.XPATH, "//button[@class='order-button']//img[@src='/static/media/burger.7f0605c2.svg']"]

class OrderWindowLocators:
    TITLE_ORDER_WINDOW_LOCATOR = [By.XPATH, "//div[@class='order-header-title']"]
    NUMBER_LOCATOR = [By.XPATH, "//div[@class='order-number']//div[@class='number']"]
    CAR_PICTURE_LOCATOR = [By.XPATH, "//div[@class='order-number']//img[@src='/static/media/economy.61e4a774.svg']"]
    RATING_DRIVER_LOCATOR = [By.XPATH, "//div[@class='order-button']//div[@class='order-btn-rating']"]
    AVATAR_DRIVER_LOCATOR = [By.XPATH, "//div[@class='order-button']//img[@src='/static/media/bender.e90e5089.svg']"]
    DRIVER_NAME_LOCATOR = [By.XPATH, "//div[@class='order-btn-group']/div[2]"]

class TaxiCostLocators:
    TARIFF_COST_LOCATOR = [By.XPATH, "//div[@class='results-text']/div[1]"]
    DETAIL_COST_LOCATOR = [By.XPATH, "//div[contains(@class,'order-details-content')]//div[contains(text(),'Стоимость')]"]

class ForCheckingCancelingLocators:
    WINDOW_LOCATOR = [By.XPATH, "//div[@class='order-body']"]
