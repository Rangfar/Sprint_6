from selenium.webdriver.common.by import By

class BasePageLocators:
    LOGO_YANDEX = (By.CLASS_NAME, "Header_LogoYandex__3TSOI")
    LOGO_SCOOTER = (By.CLASS_NAME, "Header_LogoScooter__3lsAR")

    HEADER_ORDER_BUTTON = (By.XPATH, "//div[@class='Header_Nav__AGCXC']/button[text()='Заказать']")