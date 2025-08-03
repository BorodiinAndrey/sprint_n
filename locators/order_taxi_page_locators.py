from selenium.webdriver.common.by import By


TARIFF_NAMES_LOCATORS = [By.XPATH, "//div[@class='tariff-cards']//div[contains(@class,'tcard-title')]"]
TARIFF_CARD_LOCATORS = [By.XPATH, "//div[@class='tariff-cards']//div[contains(@class,'tcard')]"]
ICON_LOCATOR = [By.XPATH, "//div[@class='tcard active']//button[@customclass='tcard-i']"]
MODAL_WINDOW_LOCATOR = [By.XPATH, "//div[@class='tcard active']//div[@class='i-floating']"]
SLEEPY_TARIFF_LOCATOR = [By.XPATH, "//div[@class='tcard']//div[text()='Сонный']"]
VACATION_TARIFF_LOCATOR = [By.XPATH, "//div[@class='tcard']//div[text()='Отпускной']"]
TALKACTIVE_TARIFF_LOCATOR = [By.XPATH, "//div[@class='tcard']//div[text()='Разговорчивый']"]
COMFORTING_TARIFF_LOCATOR = [By.XPATH, "//div[@class='tcard']//div[text()='Утешительный']"]
GLOSSY_TARIFF_LOCATOR = [By.XPATH, "//div[@class='tcard']//div[text()='Глянцевый']"]
