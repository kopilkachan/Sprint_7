import requests
from data import URL
from data import OrderData


class OrderApi:

    @staticmethod
    def create_order(order_data):
        response = requests.post(URL.ORDER_URL, json=order_data)
        return response
    
    @staticmethod
    def get_order_body_list():
        response = requests.get(URL.ORDER_URL)
        return response 
    