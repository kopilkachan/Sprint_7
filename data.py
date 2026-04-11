class URL:

    BASE_URL = 'https://qa-scooter.praktikum-services.ru/'
    CREATE_COURIER = 'api/v1/courier'
    LOGIN_COURIER = 'api/v1/courier/login'
    DELETE_COURIER = 'api/v1/courier/{id}'
    ORDER_URL = 'api/v1/orders'


class OrderData:
    
    ORDER_BLACK = {
    "firstName": "Tom",
    "lastName": "Cruise",
    "address": "Florida, talant_street 42",
    "metroStation": 4,
    "phone": "+1 234 543 23",
    "rentTime": 5,
    "deliveryDate": "2026-04-09",
    "comment": "I love children. I was even a child myself once",
    "color": ["BLACK"]
    }

    ORDER_GREY = {
    "firstName": "Mikhail",
    "lastName": "Zadornov",
    "address": "Russ st.223",
    "metroStation": 4,
    "phone": "+7 800 355 35 35",
    "rentTime": 5,
    "deliveryDate": "2025-04-09",
    "comment": "The most harmful thing is life. Everyone dies from it.",
    "color": ["GREY"]
    }

    ORDER_GREY_BLACK = {
    "firstName": "George",
    "lastName": "Carlin",
    "address": "USA STATE WHERE?",
    "metroStation": 4,
    "phone": "+10000000",
    "rentTime": 5,
    "deliveryDate": "2024-06-06",
    "comment": "Kilometers are shorter than miles. Save gas — next time, travel in kilometers.",
    "color": ["GREY", "BLACK"]
    }

    ORDER_NO_COLOR = {
    "firstName": "Salvador",
    "lastName": "Dali",
    "address": "Spain, Catalonia",
    "metroStation": 4,
    "phone": "+285558885",
    "rentTime": 5,
    "deliveryDate": "2020-06-06",
    "comment": "Don't be afraid of perfection — you'll never achieve it."
    }

    ALL_ORDERS = [ORDER_BLACK, ORDER_GREY, ORDER_GREY_BLACK, ORDER_NO_COLOR]

class AnswerMessage:
    
    NO_DATA_LOG = "Недостаточно данных для входа"
    NO_DATA_CREATE = "Недостаточно данных для создания учетной записи"
    EX_LOGIN = "Этот логин уже используется. Попробуйте другой."
    NOT_FOUND = "Учетная запись не найдена"