import allure
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

class BasePage:

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Открытие страницы сайта')
    def open_page(self, url):
        self.driver.get(url)

    @allure.step('Клик по элементу')
    def click_to_element(self, locator):
        self.driver.find_element(*locator).click()

    @allure.step('Ожидание элемента')
    def wait_load_element(self, locator):
        return WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(locator))

    @allure.step('Получение текста элемента')
    def get_text_of_element(self, locator):
        return self.driver.find_element(*locator).text

    @allure.step('Прокрутка страницы до элемента')
    def scroll_to_element(self, locator):
        self.driver.execute_script("arguments[0].scrollIntoView();", self.driver.find_element(*locator))
        WebDriverWait(self.driver, 10).until(expected_conditions.element_to_be_clickable(locator))

    @allure.step('Заполнение поля')
    def fill_field(self, locator, data):
        self.driver.find_element(*locator).send_keys(data)

    def get_url(self):
        return self.driver.current_url
    
    @allure.step('Ожидание открытия новой страницы')
    def wait_open_new_page(self):
        WebDriverWait(self.driver, 10).until(lambda d: len(d.window_handles) == 2)

    @allure.step('Переход на одну вкладку вперед')
    def switch_on_new_page(self):
        self.driver.switch_to.window(self.driver.window_handles[1])

    @allure.step('Ожидание загрузки новой страницы')
    def wait_load_new_page(self, url):
        return WebDriverWait(self.driver, 10).until(lambda d: d.current_url == url)
    