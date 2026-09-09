from selenium.webdriver.common.by import By

class OrderPageLocators:
    ORDER_PAGE_FIRST_TITLE = (By.XPATH, "//div[@class='Order_Header__BZXOb' and text()='Для кого самокат']")
    ORDER_PAGE_SECOND_TITLE = (By.XPATH, "//div[@class='Order_Header__BZXOb' and text()='Про аренду']")
    FINISH_ORDER_TITLE = (By.XPATH, "//div[text()='Хотите оформить заказ?']")
    
    #первая часть оформления заказа
    NAME_INPUT = (By.XPATH, "//input[@placeholder='* Имя']")
    SURNAME_INPUT = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS_INPUT = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    STATION_INPUT = (By.XPATH, "//input[@placeholder='* Станция метро']")
    STATION_CHOICE = (By.XPATH, "//div[text()='{}']")
    PHONE_INPUT = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    NEXT_ORDER_BUTTON = (By.CLASS_NAME, "Button_Middle__1CSJM")
    
    #вторая часть оформления заказа
    CALENDAR_INPUT = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    CALENDAR_MONTH_AND_YEAR_TITLE = (By.CLASS_NAME, "react-datepicker__current-month")
    CALENDAR_NEXT_BUTTON = (By.CLASS_NAME, "react-datepicker__navigation--next")
    CALENDAR_DAY_CHOICE = (By.XPATH, "//div[text()='{}']")
    PERIOD_INPUT = (By.XPATH, "//div[@class='Dropdown-placeholder']")
    PERIOD_MENU = (By.CLASS_NAME, "Dropdown-menu")
    PERIOD_CHOICE = (By.XPATH, "//div[text()='{}']")
    COLOR_CHECKBOX = (By.XPATH, "//label[text()='{}']")
    COMMENT_INPUT = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")
    ORDER_BUTTON = (By.XPATH, "//button[@class='Button_Button__ra12g Button_Middle__1CSJM' and text()='Заказать']")
    YES_ORDER_BUTTON = (By.XPATH, "//button[@class='Button_Button__ra12g Button_Middle__1CSJM' and text()='Да']")
    
    CONFIRM_ORDER_BUTTON = (By.XPATH, "//button[text()='Да']")
    CONFIRM_ORDER_TITLE = (By.XPATH, "//div[text()='Заказ оформлен']")
    VIEW_STATUS_BUTTON = (By.XPATH, "//button[text()='Посмотреть статус']")