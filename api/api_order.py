import requests
from data import URL
import allure


class OrderApi:

    @staticmethod
    def create_order(order_data):
        return requests.post(URL.BASE_URL + URL.ORDER_URL, json=order_data)
    
    @staticmethod
    def get_order_body_list():
        return requests.get(URL.BASE_URL + URL.ORDER_URL)
