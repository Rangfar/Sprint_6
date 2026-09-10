import pytest
import allure
from selenium.webdriver.support.wait import WebDriverWait
from constants import HOME_PAGE_URL, DZEN_URL
from pages.main_page import MainPage
from pages.order_page import OrderPage
from data.data import VALID_ORDER_DATA

@allure.suite('Позитивный сценарий с двумя наборами данных')
class TestOrder:
    @allure.title('Оформление заказа через кнопку Заказа в верхней части страницы')
    def test_order_valid_values_header_button(self, driver):
        name, surname, address, station, phone, date, period, color, comment = VALID_ORDER_DATA[0]
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        main_page.open_home_page()
        main_page.click_order_button_header()
        order_page.filling_order_form(name, surname, address, station, phone) #заполнение первой страницы заказа
        order_page.filling_confirm_order_form(date, period, color, comment) #заполнение второй страницы заказа
        assert order_page.wait_info_window() #ожидание и проверка вывода окна успешного оформления заказа
        order_page.click_status_button() #клик по кнопке Посмотреть статус (для того чтобы закрыть окно)

    @allure.title('Оформление заказа через кнопку Заказа в основной части страницы')
    def test_order_valid_values_down_botton(self, driver):
        name, surname, address, station, phone, date, period, color, comment = VALID_ORDER_DATA[1]
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        main_page.open_home_page()
        main_page.click_order_button()
        order_page.filling_order_form(name, surname, address, station, phone)
        order_page.filling_confirm_order_form(date, period, color, comment)
        assert order_page.wait_info_window()

@allure.suite('Тестирование переходов по кнопкам навигации')
class TestNavigation:
    @allure.title('Переход по кнопке Самокат')
    def test_scooter_logo(self, main_page):
        main_page.click_order_button_header()
        main_page.click_logo_scooter()
        assert main_page.get_url() == HOME_PAGE_URL

    @allure.title('Переход по кнопке Яндекс')
    def test_yandex_logo(self, driver):
        main_page = MainPage(driver)
        main_page.open_home_page()
        main_page.click_logo_yandex()
        main_page.wait_open_new_page() #ожидание открытия новой вкладки
        main_page.switch_on_new_page() #переход селениум на новую вкладку
        assert main_page.wait_load_new_page(DZEN_URL) #ожидание загрузки страницы Дзен
