import pytest
import allure
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from constants import HOME_PAGE_URL, DZEN_URL
from locators.order_page_locators import OrderPageLocators
from pages.main_page import MainPage
from pages.order_page import OrderPage
from pages.base_page import BasePage

@allure.suite('Позитивный сценарий с двумя наборами данных')
@allure.title('Оформление заказа через кнопку Заказа: {button}')
@pytest.mark.parametrize('button,name,surname,address,station,phone,date,period,color,comment',[
    ['top', 'Никифор', 'Кусочек', 'ул. Деревянная', 'Бульвар Рокоссовского', '89991231212', '08.03.2027', 'двое суток', 'чёрный жемчуг', 'это комментарий'],
    ['down', 'Великоправослав', 'Владивостокский', 'пр. Сухой', 'Водный стадион', '89446661572', '15.12.2026', 'шестеро суток', 'серая безысходность', 'совсем другой комментарий, вообще ни на что не похожий и написанный вовсе не для использования большого количества символов']
])
def test_order_valid_values(driver, button, name, surname, address, station, phone, date, period, color, comment):
    main_page = MainPage(driver)
    order_page = OrderPage(driver)
    base_page = BasePage(driver)
    main_page.open_home_page()

    #определение какую кнопку Заказать нужно нажать
    if button == 'top':
        base_page.click_order_button_header()
    elif button == 'down':
        main_page.click_order_button()

    #заполнение первой страницы заказа
    order_page.filling_order_form(name, surname, address, station, phone)
    #заполнение второй страницы заказа
    order_page.filling_confirm_order_form(date, period, color, comment)
    #ожидание и проверка того что вывелось окно успешного оформления заказа
    assert WebDriverWait(order_page.driver, 10).until(expected_conditions.visibility_of_element_located(OrderPageLocators.CONFIRM_ORDER_TITLE))
    #клик по кнопке Посмотреть статус (для того чтобы закрыть окно)
    order_page.click_status_button()

    #клик по Самокату
    base_page.click_logo_scooter_go_home_page()
    assert order_page.driver.current_url == HOME_PAGE_URL
    #клик по Яндексу
    base_page.click_logo_yandex()
    #ожидание открытия новой вкладки
    WebDriverWait(order_page.driver, 10).until(lambda driver: len(driver.window_handles) == 2)
    #переход селениум на новую вкладку
    order_page.driver.switch_to.window(order_page.driver.window_handles[1])
    #ожидание загрузки url
    assert WebDriverWait(order_page.driver, 10).until(lambda driver: driver.current_url == DZEN_URL)
