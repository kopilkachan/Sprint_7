import requests
from data import URL 
from helpers import logo_pass_name_random


class CourierAPI:

    @staticmethod
    def create_courier():
        body = logo_pass_name_random()
        response = requests.post(URL.BASE_URL + URL.CREATE_COURIER, json=body)
        del body['firstName']
        login_response = requests.post(URL.BASE_URL + URL.LOGIN_COURIER, json=body)
        courier_id = login_response.json().get('id') if login_response.status_code == 200 else None
        return response, courier_id
    
    @staticmethod
    def create_courier_double():
        body = logo_pass_name_random()
        for _ in range(2):
            response = requests.post(URL.BASE_URL + URL.CREATE_COURIER, json=body)
            login_response = requests.post(URL.BASE_URL + URL.LOGIN_COURIER, json=body)
            courier_id = login_response.json().get('id') if login_response.status_code == 200 else None
        return response, courier_id
    
    @staticmethod
    def create_courier_no_login():
        body = logo_pass_name_random()
        del body['login']
        response = requests.post(URL.BASE_URL + URL.CREATE_COURIER, json=body)
        return response
    
    @staticmethod
    def create_courier_no_pass():
        body = logo_pass_name_random()
        del body['password']
        response = requests.post(URL.BASE_URL + URL.CREATE_COURIER, json=body)
        return response
    
    @staticmethod
    def login_courier():
        body = logo_pass_name_random()
        requests.post(URL.BASE_URL + URL.CREATE_COURIER, json=body)
        del body['firstName']
        response = requests.post(URL.BASE_URL + URL.LOGIN_COURIER, json=body)
        return response
    
    @staticmethod
    def login_courier_no_pass():
        body = logo_pass_name_random()
        requests.post(URL.BASE_URL + URL.CREATE_COURIER, json=body)
        login_body = body.copy()
        del login_body['firstName']
        login_response = requests.post(URL.BASE_URL + URL.LOGIN_COURIER, json=login_body)
        courier_id = login_response.json().get('id') if login_response.status_code == 200 else None
        del body['password']
        del body['firstName']
        response = requests.post(URL.BASE_URL + URL.LOGIN_COURIER, json=body)
        return response, courier_id
    
    @staticmethod
    def login_courier_no_login():
        body = logo_pass_name_random()
        requests.post(URL.BASE_URL + URL.CREATE_COURIER, json=body)
        login_body = body.copy()
        login_response = requests.post(URL.BASE_URL + URL.LOGIN_COURIER, json=login_body)
        courier_id = login_response.json().get('id') if login_response.status_code == 200 else None
        del body['firstName'] 
        del body['login']
        response = requests.post(URL.BASE_URL + URL.LOGIN_COURIER, json=body)
        return response, courier_id
    
    @staticmethod
    def login_courier_invalid_login():
        body = logo_pass_name_random()
        body['login'] = 'Easter egg'
        response = requests.post(URL.BASE_URL + URL.LOGIN_COURIER, json=body)
        return response

    @staticmethod
    def login_courier_invalid_pass():
        body = logo_pass_name_random()
        body['password'] = 'Easter egg'
        response = requests.post(URL.BASE_URL + URL.LOGIN_COURIER, json=body)
        return response
    