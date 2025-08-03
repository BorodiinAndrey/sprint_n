from selenium.webdriver.common.by import By


FROM_FIELD_LOCATOR = [By.XPATH, "//input[@placeholder='Хамовнический Вал, 18']"]
TO_FIELD_LOCATOR = [By.XPATH, "//input[@placeholder='Льва Толстого, 16']"]
CALL_TAXI_BUTTON_LOCATOR = [By.XPATH, "//button[text()='Вызвать такси']"]
