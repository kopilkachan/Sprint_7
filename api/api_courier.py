import requests
from data import URL 
from helpers import logo_pass_name_random


class CourierAPI:

    @staticmethod
    def delete_courier(courier_id):
        requests.delete(URL.DELETE_COURIER.format(id=courier_id))

    @staticmethod
    def create_courier():
        body = logo_pass_name_random()
        response = requests.post(URL.CREATE_COURIER, json=body)
        del body['firstName']
        requests.post(URL.LOGIN_COURIER, json=body)
        return response
        
    @staticmethod
    def create_courier_double():
        body = logo_pass_name_random()
        for _ in range(2):
            response = requests.post(URL.CREATE_COURIER, json=body)
        return response
    
    @staticmethod
    def create_courier_no_login():
        body = logo_pass_name_random()
        del body['login']
        response = requests.post(URL.CREATE_COURIER, json=body)
        return response
    
    @staticmethod
    def create_courier_no_pass():
        body = logo_pass_name_random()
        del body['password']
        response = requests.post(URL.CREATE_COURIER, json=body)
        return response
    
    @staticmethod
    def login_courier():
        body = logo_pass_name_random()
        requests.post(URL.CREATE_COURIER, json=body)
        del body['firstName']
        response = requests.post(URL.LOGIN_COURIER, json=body)
        return response
    
    
    @staticmethod
    def login_courier_no_pass():
        body = logo_pass_name_random()
        requests.post(URL.CREATE_COURIER, json=body)
        del body['firstName'] 
        del body['password']
        response = requests.post(URL.LOGIN_COURIER, json=body)
        return response
    
    @staticmethod
    def login_courier_no_login():
        body = logo_pass_name_random()
        requests.post(URL.CREATE_COURIER, json=body)
        del body['firstName'] 
        del body['login']
        response = requests.post(URL.LOGIN_COURIER, json=body)
        return response

    @staticmethod
    def login_courier_invalid_login():
        body = logo_pass_name_random()
        requests.post(URL.CREATE_COURIER, json=body)
        body['login'] = 'Easter egg'
        response = requests.post(URL.LOGIN_COURIER, json=body)
        return response

    @staticmethod
    def login_courier_invalid_pass():
        body = logo_pass_name_random()
        requests.post(URL.CREATE_COURIER, json=body)
        body['password'] = 'Easter egg'
        response = requests.post(URL.LOGIN_COURIER, json=body)
        return response
    