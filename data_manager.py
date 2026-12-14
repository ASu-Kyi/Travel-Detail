import requests
from dotenv import load_dotenv
import os

class DataManager:
    #This class is responsible for talking to the Google Sheet.
    def __init__(self):
        load_dotenv()
        self.url = os.getenv("SHEETY_URL")
        self.authz = os.getenv("AUTH_SHEETY")
        self.headers = {
            "Content-Type": "application/json",
            "Authorization": f"{self.authz}"
        }
        self.destination_data = {}

    def sheet_data(self):
        response = requests.get(url=self.url, headers=self.headers)
        data = response.json()
        self.destination_data = data["prices"]
        return self.destination_data

    # ====================== Updated the price in the spreadsheet ==============================

    def update_lowest_price(self, row_id, new_price):
        new_data = {
            "price": {
                "lowestPrice" : new_price
            }
        }
        requests.put(
            url=f"{self.url}/{row_id}",
            json=new_data,
            headers=self.headers
        )