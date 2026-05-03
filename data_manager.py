import os
import requests
from django.utils.datetime_safe import new_date
from requests.auth import HTTPBasicAuth
from dotenv import load_dotenv

SHEETY_PRICES_ENDPOINT = "https://api.sheety.co/cf76a910c6463249c9d31e4b394198fe/flightDealsNew/prices"

load_dotenv()

class DataManager:
    #This class is responsible for talking to the Google Sheet.
    def __init__(self):
        self._user = os.environ["SHEETY_USERNAME"]
        self._password = os.environ["SHEETY_PASSWORD"]
        self._authorization = HTTPBasicAuth(self._user, self._password)
        self.destination_data = {}

    def get_destination(self):
        response = requests.get(
            url=SHEETY_PRICES_ENDPOINT,
            auth=self._authorization,
        )
        data = response.json()
        # print(response.from_cache)  # type: ignore
        self.destination_data = data["prices"]
        return self.destination_data

    def update_lowest_price(self, row_id, new_price):
        new_data = {
            "price": {
                "lowestPrice": new_price  # new value
            }
        }

        response = requests.put(
            url=f"{SHEETY_PRICES_ENDPOINT}/{row_id}",
            json=new_data,
            auth=self._authorization
        )

        print(response.text)