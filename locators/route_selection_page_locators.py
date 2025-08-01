from selenium.webdriver.common.by import By


BLOCK_ROUTE_SELECTION_LOCATOR = [By.XPATH, "//*[@class='type-picker shown']"]
FREE_AUTO_TEXT_LOCATOR = [By.XPATH, "//div[text()='Авто Бесплатно']"]
DURATION_FREE_TEXT_LOCATOR = [By.XPATH, "//div[text()='В пути 0 мин.']"]
TAXI_COST_TEXT_LOCATOR = [By.XPATH, "//div[text()='Такси ~ 194 руб.']"]
DURATION_COST_TEXT_LOCATOR = [By.XPATH, "//div[text()='В пути 4 мин.']"]
