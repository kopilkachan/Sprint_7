from api.api_courier import CourierAPI 
import allure


class TestCreateCourier:

    @allure.title('Создание курьреа с валидными данными')
    def test_create_courier_new_body_201(self):
        response = CourierAPI.create_courier()
        assert response.status_code == 201
        login = CourierAPI.login_courier()
        CourierAPI.delete_courier(login.json().get('id'))
    
    @allure.title('Создание курьеров с одинаковыми данными')
    def test_double_courier_login_409(self):  
        response = CourierAPI.create_courier_double()
        assert response.status_code == 409
        assert response.json().get('message') == "Этот логин уже используется. Попробуйте другой."

    @allure.title('Создание курьера без логина')
    def test_create_courier_not_login_400(self):
        response = CourierAPI.create_courier_no_login()
        assert response.status_code == 400
        assert response.json().get('message') == "Недостаточно данных для создания учетной записи"

    @allure.title('Создание курьера без пароля')
    def test_create_courier_not_pass_400(self):
        response = CourierAPI.create_courier_no_pass()
        assert response.status_code == 400
        assert response.json().get('message') == "Недостаточно данных для создания учетной записи"


class TestLoginCourier:

    @allure.title('Вход курьера с валидными данными')
    def test_login_courier_200(self):
        response = CourierAPI.login_courier()
        assert response.status_code == 200 
        assert type(response.json().get('id')) is int
        CourierAPI.delete_courier(response.json().get('id'))

    @allure.title('Вход курьера без передачи логина')
    def test_login_courier_no_login_400(self):
        response = CourierAPI.login_courier_no_login()
        assert response.status_code == 400
        assert response.json().get('message') == "Недостаточно данных для входа"

    @allure.title('Вход курьера без передачи пароля')
    def test_login_courier_no_password_504(self):
        response = CourierAPI.login_courier_no_pass()
        assert response.status_code == 504
    
    @allure.title('Вход курьера с невалидным логином')
    def test_login_courier_invalid_login_404(self):
        response = CourierAPI.login_courier_invalid_login()
        assert response.status_code == 404
        assert response.json().get('message') == "Учетная запись не найдена"

    @allure.title('Вход курьера с невалидным паролем')
    def test_login_courier_invalid_pass_404(self):
        response = CourierAPI.login_courier_invalid_pass()
        assert response.status_code == 404
        assert response.json().get('message') == "Учетная запись не найдена"
        