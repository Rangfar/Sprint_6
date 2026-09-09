import allure
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators.base_page_locators import BasePageLocators
from locators.order_page_locators import OrderPageLocators

class OrderPage():

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Заполнение первой формы страницы')
    def filling_order_form(self, name, surname, address, metro, phone):
        self.driver.find_element(*OrderPageLocators.NAME_INPUT).send_keys(name)
        self.driver.find_element(*OrderPageLocators.SURNAME_INPUT).send_keys(surname)
        self.driver.find_element(*OrderPageLocators.ADDRESS_INPUT).send_keys(address)
        self.driver.find_element(*OrderPageLocators.STATION_INPUT).click()
        WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located((OrderPageLocators.STATION_CHOICE[0], OrderPageLocators.STATION_CHOICE[1].format(metro))))
        self.driver.find_element(OrderPageLocators.STATION_CHOICE[0], OrderPageLocators.STATION_CHOICE[1].format(metro)).click()
        self.driver.find_element(*OrderPageLocators.PHONE_INPUT).send_keys(phone)
            
        self.driver.find_element(*OrderPageLocators.NEXT_ORDER_BUTTON).click()
        WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(OrderPageLocators.ORDER_PAGE_SECOND_TITLE))

    @allure.step('Заполнение второй формы страницы')
    def filling_confirm_order_form(self, date, period, color, comment):
        self.set_calendar(date)
        self.driver.find_element(*OrderPageLocators.PERIOD_INPUT).click()
        WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(OrderPageLocators.PERIOD_MENU))
        self.driver.find_element(OrderPageLocators.PERIOD_CHOICE[0], OrderPageLocators.PERIOD_CHOICE[1].format(period)).click()
        self.driver.find_element(OrderPageLocators.COLOR_CHECKBOX[0], OrderPageLocators.COLOR_CHECKBOX[1].format(color)).click()
        self.driver.find_element(*OrderPageLocators.COMMENT_INPUT).send_keys(comment)
        self.driver.find_element(*OrderPageLocators.ORDER_BUTTON).click()
        WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(OrderPageLocators.FINISH_ORDER_TITLE))
        self.driver.find_element(*OrderPageLocators.YES_ORDER_BUTTON).click()

    def set_calendar(self, date):
        day, month, year = date.split('.')
        day = int(day)
        self.driver.find_element(*OrderPageLocators.CALENDAR_INPUT).click()
        month_list = {"01": "январь", "02": "февраль", "03": "март", "04": "апрель", "05": "май", "06": "июнь", "07": "июль", "08": "август", "09": "сентябрь", "10": "октябрь", "11": "ноябрь", "12": "декабрь"}
    
        #пролистывание вперед до нужного месяца и года
        while self.driver.find_element(*OrderPageLocators.CALENDAR_MONTH_AND_YEAR_TITLE).text != f'{month_list[month]} {year}':
            self.driver.find_element(*OrderPageLocators.CALENDAR_NEXT_BUTTON).click()
    
        #клик по дню в календаре
        self.driver.find_element(OrderPageLocators.CALENDAR_DAY_CHOICE[0], OrderPageLocators.CALENDAR_DAY_CHOICE[1].format(day)).click()

    @allure.step('Подтверждение заказа')
    def click_confirm_order(self):
        self.driver.find_element(*OrderPageLocators.CONFIRM_ORDER_BUTTON).click()

    @allure.step('Выход со страницы оформления заказа')
    def click_status_button(self):
        self.driver.find_element(*OrderPageLocators.VIEW_STATUS_BUTTON).click()
        WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(BasePageLocators.LOGO_SCOOTER))
        