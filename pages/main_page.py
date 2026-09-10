import allure
from constants import HOME_PAGE_URL
from locators.base_page_locators import BasePageLocators
from locators.main_page_locators import MainPageLocators
from locators.order_page_locators import OrderPageLocators
from pages.base_page import BasePage

class MainPage(BasePage):

    @allure.step('Открытие главной страницы сайта')
    def open_home_page(self):
        self.open_page(HOME_PAGE_URL)
        self.wait_load_element(MainPageLocators.MAIN_PAGE_TITLE)

    @allure.step('Поиск и клик по элементу списка')
    def find_and_click_list_element(self, locator):
        self.scroll_to_element(locator)
        self.click_to_element(locator)

    @allure.step('Клик по кнопке Заказать в верхней части страницы')
    def click_order_button_header(self):
        self.click_to_element(BasePageLocators.HEADER_ORDER_BUTTON)
        self.wait_load_element(OrderPageLocators.ORDER_PAGE_FIRST_TITLE)

    @allure.step('Клик по кнопке Заказать в основной части страницы')
    def click_order_button(self):
        self.scroll_to_element(MainPageLocators.BODY_ORDER_BUTTON)
        self.click_to_element(MainPageLocators.BODY_ORDER_BUTTON)
        self.wait_load_element(OrderPageLocators.ORDER_PAGE_FIRST_TITLE)

    @allure.step('Клик по слову Самокат')
    def click_logo_scooter(self):
        self.click_to_element(BasePageLocators.LOGO_SCOOTER)
        self.wait_load_element(MainPageLocators.MAIN_PAGE_TITLE)
        
    @allure.step('Клик по слову Яндекс')
    def click_logo_yandex(self):
        self.click_to_element(BasePageLocators.LOGO_YANDEX)
