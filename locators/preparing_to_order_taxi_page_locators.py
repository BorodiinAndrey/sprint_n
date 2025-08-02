from selenium.webdriver.common.by import By

RESULT_TEXT_LOCATOR = [By.XPATH, "//div[@class='results-text']"]
OPTIMUM_TAB_LOCATOR = [By.XPATH, "//div[text()='Оптимальный']"]
YOUR_TAB_LOCATOR = [By.XPATH, "//div[text()='Свой']"]
ACTIV_TAB_LOCATOR = [By.XPATH, "//div[@class='mode active']"]
MOVEMENT_TYPES_LOCATOR = [By.XPATH, "//div[@class='types-container']//div[contains(@class,'type')]"]
CALL_TAXI_BUTTON_LOCATOR = [By.XPATH, "//button[text()='Вызвать такси']"]
CAR_PANEL_LOCATOR = [By.XPATH, "//div[@class='tariff-picker shown']"]
DRIVE_BUTTON_LOCATOR = [By.XPATH, "//div[@class='type drive']"]
BOOK_BUTTON_LOCATOR = [By.XPATH, "//button[text()='Забронировать']"]
