import pytest
from selenium import webdriver
from pages.main_page import MainPage

@pytest.fixture
def driver():
    driver = webdriver.Firefox()
    yield driver
    driver.quit()

@pytest.fixture
def main_page(driver):
    main_page = MainPage(driver)
    main_page.open_home_page()
    return main_page
