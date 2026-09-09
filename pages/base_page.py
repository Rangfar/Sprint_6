import allure
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators.base_page_locators import BasePageLocators
from locators.order_page_locators import OrderPageLocators

class BasePage:

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Клик по кнопке Заказать в верхней части страницы')
    def click_order_button_header(self):
        self.driver.find_element(*BasePageLocators.HEADER_ORDER_BUTTON).click()
        WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(OrderPageLocators.ORDER_PAGE_FIRST_TITLE))

    @allure.step('Клик по слову Самокат')
    def click_logo_scooter_go_home_page(self):
        self.driver.find_element(*BasePageLocators.LOGO_SCOOTER).click()
    
    @allure.step('Клик по слову Яндекс')
    def click_logo_yandex(self):
        self.driver.find_element(*BasePageLocators.LOGO_YANDEX).click()
    