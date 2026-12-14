#This file will need to use the DataManager,FlightSearch, FlightData, NotificationManager classes to achieve the program requirements.

import requests_cache
from datetime import datetime, timedelta
import flight_search as sfs
from data_manager import DataManager
from pprint import pprint
import flight_data
import notification_manager as mn
import time

# ======================= Set the Dates ===============================
while True:
    time.sleep(60)
    today = datetime.now()
    day_6month = today + timedelta(days=182)
    
    requests_cache.install_cache('flight_cache',
                                 urls_expire_after={
                                     "*.sheety.co*": requests_cache.DO_NOT_CACHE,
                                     "*": 3600,
                                 })
    
    data_manager = DataManager()
    sheet_data = data_manager.sheet_data()
    pprint(f"sheet_data {sheet_data}")
    
    flight_search = sfs.FlightSearch()
    flight_search_result = (flight_search.check_flights("HND", "AUS", today.strftime("%Y-%m-%d"), day_6month.strftime("%Y-%m-%d")))
    pprint(flight_search_result)
    
    cheapest_flight = flight_data.find_cheapest_flight(flight_search_result, day_6month.strftime("%Y-%m-%d"))
    pprint(f"{sheet_data[0]['city']}: GBP {cheapest_flight.price}")
    print(f"cheapest_flight_price {cheapest_flight.price} and {sheet_data[0]['lowestPrice']}")
    if cheapest_flight.price != "N/A" and cheapest_flight.price < sheet_data[0]['lowestPrice']:
        pprint(f"Lower price flight found to {sheet_data[0]['city']}!")
        data_manager.update_lowest_price(sheet_data[0]["id"], cheapest_flight.price)
        message = f"Lower price flight found to {sheet_data[0]['city']}!"
        notification_manager = mn.NotificationManager()
        notification_manager.send_notification(message)
