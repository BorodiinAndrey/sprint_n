from selenium.webdriver.common.by import By


TARIFF_NAMES_LOCATORS = [By.XPATH, "//div[@class='tariff-cards']//div[contains(@class,'tcard-title')]"]
TARIFF_CARD_LOCATORS = [By.XPATH, "//div[@class='tariff-cards']//div[contains(@class,'tcard')]"]