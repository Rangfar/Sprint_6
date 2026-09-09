from selenium.webdriver.common.by import By

class MainPageLocators:
    MAIN_PAGE_TITLE = (By.XPATH, "//div[@class='Home_Header__iJKdX'][text()='Самокат ']")

    QUESTIONS_HOW_COST = (By.ID, "accordion__heading-0")
    QUESTIONS_WANT_MORE_SCOOTER = (By.ID, "accordion__heading-1")
    QUESTIONS_HOW_CALCULATE_IT = (By.ID, "accordion__heading-2")
    QUESTIONS_ORDER_TODAY = (By.ID, "accordion__heading-3")
    QUESTIONS_EXTEND_ORDER = (By.ID, "accordion__heading-4")
    QUESTIONS_GET_CHARGER = (By.ID, "accordion__heading-5")
    QUESTIONS_CANCELL_ORDER = (By.ID, "accordion__heading-6")
    QUESTIONS_BEUOND_MKAD = (By.ID, "accordion__heading-7")
    
    ANSWER_HOW_COST = (By.ID, "accordion__panel-0")
    ANSWER_WANT_MORE_SCOOTER = (By.ID, "accordion__panel-1")
    ANSWER_HOW_CALCULATE_IT = (By.ID, "accordion__panel-2")
    ANSWER_ORDER_TODAY = (By.ID, "accordion__panel-3")
    ANSWER_EXTEND_ORDER = (By.ID, "accordion__panel-4")
    ANSWER_GET_CHARGER = (By.ID, "accordion__panel-5")
    ANSWER_CANCELL_ORDER = (By.ID, "accordion__panel-6")
    ANSWER_BEUOND_MKAD = (By.ID, "accordion__panel-7")
    
    BODY_ORDER_BUTTON = (By.XPATH, "//button[@class='Button_Button__ra12g Button_Middle__1CSJM' and text()='Заказать']")