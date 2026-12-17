#This file will need to use the DataManager,FlightSearch, FlightData, NotificationManager classes to achieve the program requirements.

import requests_cache
from datetime import datetime, timedelta
import flight_search as sfs
from pprint import pprint
import flight_data
import notification_manager as mn

# ======================= Set the Dates ===============================

notification_manager = mn.NotificationManager()
tomorrow = datetime.now() + timedelta(days=1)
six_month_from_today = tomorrow + timedelta(days=182)
ORGIN_CITY_IATA = "ABR"

requests_cache.install_cache('flight_cache',
                             urls_expire_after={
                                 "*.sheety.co*": requests_cache.DO_NOT_CACHE,
                                 "*": 10,
                             })

# data_manager = DataManager()
sheet_data_prices = [

        {
          "city": "Paris",
          "iataCode": "CDG",
          "lowestPrice": 1690,
          "id": 2
        },
        {
          "city": "Frankfurt",
          "iataCode": "FRA",
          "lowestPrice": 12345,
          "id": 3
        },
        {
          "city": "Tokyo",
          "iataCode": "HND",
          "lowestPrice": 485,
          "id": 4
        }
    ]

sheet_data_users = [
    {
     "timestamp": "12/14/2026 8:06:43",
      "whatIsYourFirstName?": "Su Nandar",
      "whatIsYourLastName?": "Win",
      "whatIsYourEmail?": "sunandarwin20220925@gmail.com",
      "id": 2
    },
  ]

# pprint(f"sheet_data_users {sheet_data_users}")

flight_search = sfs.FlightSearch()
# flight_search_result = (flight_search.check_flights("LHR", "HND", today.strftime("%Y-%m-%d"), day_6month.strftime("%Y-%m-%d")))
# pprint(flight_search_result)

# ========================= Find Cheap Flights ==========================

for destination in sheet_data_prices:
    pprint(f"Getting flights for {destination['city']}...")
    flights = flight_search.check_flights(
             ORGIN_CITY_IATA,
             destination["iataCode"],
             from_time=tomorrow,
             to_time=six_month_from_today,
             is_direct=True
    )
    cheapest_flight = flight_data.find_cheapest_flight(flights, return_date=six_month_from_today.strftime("%Y-%m-%d"))
    if cheapest_flight.price == "N/A":
        pprint(f"No direct flight to {destination["city"]}. Looking for indirect flights...")
        flights = flight_search.check_flights(
            ORGIN_CITY_IATA,
            destination["iataCode"],
            from_time=tomorrow,
            to_time=six_month_from_today,
            is_direct=False
        )
        cheapest_flight = flight_data.find_cheapest_flight(flights,
                                                           return_date=six_month_from_today.strftime("%Y-%m-%d"))
    else:
        pprint(f"Getting direct flights for {destination["city"]}...")

    if cheapest_flight.price != "N/A" and cheapest_flight.price < destination['lowestPrice']:

        if cheapest_flight.stops == 0:
            message = f"Low price alert! Only GBP {cheapest_flight.price} to fly direct "\
                      f"from {cheapest_flight.origin_airport} to {cheapest_flight.destination_airport}, "\
                      f"with {cheapest_flight.stops} stop(s) "\
                      f"on {cheapest_flight.out_date} util {
                        cheapest_flight.return_date
                      }"
        else:
            message = f"Low price alert! Only GBP {cheapest_flight.price} to fly "\
                      f"from {cheapest_flight.origin_airport} to {cheapest_flight.destination_airport}, "\
                      f"with {cheapest_flight.stops} stop(s) "\
                      f"departing onf {cheapest_flight.out_date} and returning on {cheapest_flight.return_date}."

        pprint(f"Check your email. Lower price flight found to {destination['city']}.")
        notification_manager.send_notification(message, sheet_data_users)

pprint(sheet_data_prices)
