import pytest
from data import URL
import requests


@pytest.fixture
def delete_courier():
    container = {"courier_id": None}  
    yield container
    if container["courier_id"]:
        requests.delete(URL.BASE_URL + URL.DELETE_COURIER.format(id=container["courier_id"]))