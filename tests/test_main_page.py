import pytest
import allure
from data.data import QUESTIONS_DATA

@allure.suite('Проверка открытия пунктов списка Вопросов о важном')
class TestQuestionsImportantThings:
    @allure.title('{name}')
    @pytest.mark.parametrize('name, questions, answer, result', QUESTIONS_DATA)
    def test_open_question(self, name, main_page, questions, answer, result):
        main_page.find_and_click_list_element(questions)
        main_page.wait_load_element(answer)
        assert main_page.get_text_of_element(answer) == result
