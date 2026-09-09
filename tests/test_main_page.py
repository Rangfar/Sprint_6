import allure
from locators.main_page_locators import MainPageLocators

@allure.suite('Проверка открытия пунктов списка Вопросов о важном')
@allure.title('Сколько это стоит? И как оплатить?')
def test_open_question_how_cost(main_page):
    main_page.find_and_click_list_element(MainPageLocators.QUESTIONS_HOW_COST)
    assert main_page.get_text_answer(MainPageLocators.ANSWER_HOW_COST) == "Сутки — 400 рублей. Оплата курьеру — наличными или картой."

@allure.suite('Проверка открытия пунктов списка Вопросов о важном')
@allure.title('Хочу сразу несколько самокатов! Так можно?')
def test_open_question_want_more_scooter(main_page):
    main_page.find_and_click_list_element(MainPageLocators.QUESTIONS_WANT_MORE_SCOOTER)
    assert main_page.get_text_answer(MainPageLocators.ANSWER_WANT_MORE_SCOOTER) == "Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим."

@allure.suite('Проверка открытия пунктов списка Вопросов о важном')
@allure.title('Как рассчитывается время аренды?')
def test_open_questions_how_calculate_it(main_page):
    main_page.find_and_click_list_element(MainPageLocators.QUESTIONS_HOW_CALCULATE_IT)
    assert main_page.get_text_answer(MainPageLocators.ANSWER_HOW_CALCULATE_IT) == "Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30."

@allure.suite('Проверка открытия пунктов списка Вопросов о важном')
@allure.title('Можно ли заказать самокат прямо на сегодня?')
def test_open_question_order_today(main_page):
    main_page.find_and_click_list_element(MainPageLocators.QUESTIONS_ORDER_TODAY)
    assert main_page.get_text_answer(MainPageLocators.ANSWER_ORDER_TODAY) == "Только начиная с завтрашнего дня. Но скоро станем расторопнее."

@allure.suite('Проверка открытия пунктов списка Вопросов о важном')
@allure.title('Можно ли продлить заказ или вернуть самокат раньше?')
def test_open_question_extend_order(main_page):
    main_page.find_and_click_list_element(MainPageLocators.QUESTIONS_EXTEND_ORDER)
    assert main_page.get_text_answer(MainPageLocators.ANSWER_EXTEND_ORDER) == "Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010."

@allure.suite('Проверка открытия пунктов списка Вопросов о важном')
@allure.title('Вы привозите зарядку вместе с самокатом?')
def test_open_question_get_charger(main_page):
    main_page.find_and_click_list_element(MainPageLocators.QUESTIONS_GET_CHARGER)
    assert main_page.get_text_answer(MainPageLocators.ANSWER_GET_CHARGER) == "Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится."

@allure.suite('Проверка открытия пунктов списка Вопросов о важном')
@allure.title('Можно ли отменить заказ?')
def test_open_question_cancell_order(main_page):
    main_page.find_and_click_list_element(MainPageLocators.QUESTIONS_CANCELL_ORDER)
    assert main_page.get_text_answer(MainPageLocators.ANSWER_CANCELL_ORDER) == "Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои."

@allure.suite('Проверка открытия пунктов списка Вопросов о важном')
@allure.title('Я живу за МКАДом, привезёте?')
def test_open_questions_beyond_mcad(main_page):
    main_page.find_and_click_list_element(MainPageLocators.QUESTIONS_BEUOND_MKAD)
    assert main_page.get_text_answer(MainPageLocators.ANSWER_BEUOND_MKAD) == "Да, обязательно. Всем самокатов! И Москве, и Московской области."
