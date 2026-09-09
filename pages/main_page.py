import allure
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from constants import HOME_PAGE_URL
from locators.main_page_locators import MainPageLocators
from locators.order_page_locators import OrderPageLocators

class MainPage:

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Открытие главной страницы сайта')
    def open_home_page(self):
        self.driver.get(HOME_PAGE_URL)
        WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(MainPageLocators.MAIN_PAGE_TITLE))

    def scroll_to_element(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView();", self.driver.find_element(*element))
        WebDriverWait(self.driver, 10).until(expected_conditions.element_to_be_clickable(element))

    @allure.step('Поиск и клик по элементу списка')
    def find_and_click_list_element(self, element_locator):
        self.scroll_to_element(element_locator)
        self.driver.find_element(*element_locator).click()

    @allure.step('Получен текст ответа на вопрос списка')
    def get_text_answer(self, element_locator):
        return self.driver.find_element(*element_locator).text

    @allure.step('Клик по кнопке Заказать в основной части страницы')
    def click_order_button(self):
        self.driver.execute_script("arguments[0].scrollIntoView();", self.driver.find_element(*MainPageLocators.BODY_ORDER_BUTTON))
        self.driver.find_element(*MainPageLocators.BODY_ORDER_BUTTON).click()
        WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(OrderPageLocators.ORDER_PAGE_FIRST_TITLE))
