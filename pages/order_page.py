import allure
from locators.order_page_locators import OrderPageLocators
from pages.base_page import BasePage

class OrderPage(BasePage):

    @allure.step('Заполнение первой формы страницы')
    def filling_order_form(self, name, surname, address, metro, phone):
        self.fill_field(OrderPageLocators.NAME_INPUT, name)
        self.fill_field(OrderPageLocators.SURNAME_INPUT, surname)
        self.fill_field(OrderPageLocators.ADDRESS_INPUT, address)
        self.click_to_element(OrderPageLocators.STATION_INPUT)
        self.wait_load_element((OrderPageLocators.STATION_CHOICE[0], OrderPageLocators.STATION_CHOICE[1].format(metro)))
        self.click_to_element((OrderPageLocators.STATION_CHOICE[0], OrderPageLocators.STATION_CHOICE[1].format(metro)))
        self.fill_field(OrderPageLocators.PHONE_INPUT, phone)
        self.click_to_element(OrderPageLocators.NEXT_ORDER_BUTTON)
        self.wait_load_element(OrderPageLocators.ORDER_PAGE_SECOND_TITLE)

    @allure.step('Заполнение второй формы страницы')
    def filling_confirm_order_form(self, date, period, color, comment):
        self.set_calendar(date)
        self.click_to_element(OrderPageLocators.PERIOD_INPUT)
        self.wait_load_element(OrderPageLocators.PERIOD_MENU)
        self.click_to_element((OrderPageLocators.PERIOD_CHOICE[0], OrderPageLocators.PERIOD_CHOICE[1].format(period)))
        self.click_to_element((OrderPageLocators.COLOR_CHECKBOX[0], OrderPageLocators.COLOR_CHECKBOX[1].format(color)))
        self.fill_field(OrderPageLocators.COMMENT_INPUT, comment)
        self.click_to_element(OrderPageLocators.ORDER_BUTTON)
        self.wait_load_element(OrderPageLocators.FINISH_ORDER_TITLE)
        self.click_to_element(OrderPageLocators.YES_ORDER_BUTTON)

    def set_calendar(self, date):
        day, month, year = date.split('.')
        day = int(day)
        self.click_to_element(OrderPageLocators.CALENDAR_INPUT)
        month_list = {"01": "январь", "02": "февраль", "03": "март", "04": "апрель", "05": "май", "06": "июнь", "07": "июль", "08": "август", "09": "сентябрь", "10": "октябрь", "11": "ноябрь", "12": "декабрь"}
    
        #пролистывание вперед до нужного месяца и года
        while self.get_text_of_element(OrderPageLocators.CALENDAR_MONTH_AND_YEAR_TITLE) != f'{month_list[month]} {year}':
            self.click_to_element(OrderPageLocators.CALENDAR_NEXT_BUTTON)
    
        #клик по дню в календаре
        self.click_to_element((OrderPageLocators.CALENDAR_DAY_CHOICE[0], OrderPageLocators.CALENDAR_DAY_CHOICE[1].format(day)))

    @allure.step('Подтверждение заказа')
    def click_confirm_order(self):
        self.click_to_element(OrderPageLocators.CONFIRM_ORDER_BUTTON)

    @allure.step('Выход со страницы оформления заказа')
    def click_status_button(self):
        self.click_to_element(OrderPageLocators.VIEW_STATUS_BUTTON)

    @allure.step('Ожидание открытия окна об успешности заказа')
    def wait_info_window(self):
        return self.wait_load_element(OrderPageLocators.CONFIRM_ORDER_TITLE)
        