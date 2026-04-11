from api.api_courier import CourierAPI
import allure
from data import AnswerMessage

class TestCreateCourier:

    @allure.title('Создание курьреа с валидными данными')
    def test_create_courier_new_body_201(self, delete_courier):
        with allure.step('Отправка post запроса создния курьера'):
            response, courier_id = CourierAPI.create_courier()
            assert response.status_code == 201
            delete_courier["courier_id"] = courier_id
    
    @allure.title('Создание курьеров с одинаковыми данными')
    def test_double_courier_login_409(self, delete_courier):
        with allure.step('Отправка post запроса создния курьера два раза'):
            response, courier_id = CourierAPI.create_courier_double()
            assert response.status_code == 409
            assert response.json().get('message') == AnswerMessage.EX_LOGIN
            delete_courier["courier_id"] = courier_id

    @allure.title('Создание курьера без логина')
    def test_create_courier_not_login_400(self):
        with allure.step('Отправка post запроса создния курьера без логина'):
            response = CourierAPI.create_courier_no_login()
            assert response.status_code == 400
            assert response.json().get('message') == AnswerMessage.NO_DATA_CREATE

    @allure.title('Создание курьера без пароля')
    def test_create_courier_not_pass_400(self):
        with allure.step('Отправка post запроса создния курьера без пароля'):
            response = CourierAPI.create_courier_no_pass()
            assert response.status_code == 400
            assert response.json().get('message') == AnswerMessage.NO_DATA_CREATE

class TestLoginCourier:

    @allure.title('Вход курьера с валидными данными')
    def test_login_courier_200(self, delete_courier):
        with allure.step('Отправка post запроса на вход курьера с валидными данными'):
            response = CourierAPI.login_courier()
            assert response.status_code == 200 
            assert type(response.json().get('id')) is int

            courier_id = response.json().get("id")
            delete_courier["courier_id"] = courier_id

    @allure.title('Вход курьера без передачи логина')
    def test_login_courier_no_login_400(self, delete_courier):
        with allure.step('Отправка post запроса на вход курьера без логина'):
            response, courier_id = CourierAPI.login_courier_no_login()
            assert response.status_code == 400
            assert response.json().get('message') == AnswerMessage.NO_DATA_LOG
            delete_courier["courier_id"] = courier_id

    @allure.title('Вход курьера без передачи пароля')
    def test_login_courier_no_password_504(self, delete_courier):
        with allure.step('Отправка post запроса на вход курьера без пароля'):
            response, courier_id = CourierAPI.login_courier_no_pass()
            assert response.status_code == 504
            delete_courier["courier_id"] = courier_id
    
    @allure.title('Вход курьера с невалидным логином')
    def test_login_courier_invalid_login_404(self):
        with allure.step('Отправка post запроса на вход курьера с невалидным логином'):
            response = CourierAPI.login_courier_invalid_login()
            assert response.status_code == 404
            assert response.json().get('message') == AnswerMessage.NOT_FOUND

    @allure.title('Вход курьера с невалидным паролем')
    def test_login_courier_invalid_pass_404(self):
        with allure.step('Отправка post запроса на вход курьера с валидным паролем'):
            response = CourierAPI.login_courier_invalid_pass()
            assert response.status_code == 404
            assert response.json().get('message') == AnswerMessage.NOT_FOUND
        