from selenium.webdriver.common.by import By


FROM_FIELD_LOCATOR = [By.XPATH, "//input[@placeholder='Хамовнический Вал, 18']"]
TO_FIELD_LOCATOR = [By.XPATH, "//input[@placeholder='Льва Толстого, 16']"]
WAYPOINT_LOCATOR = [By.XPATH, "//*[@class='ymaps-2-1-79-route-pin__label-a']"]