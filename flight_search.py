from dotenv import load_dotenv
import os
import requests
import serpapi


class FlightSearch:
    #This class is responsible for talking to the Flight Search API.
    def __init__(self):
        load_dotenv()
        self.api_key = os.getenv("SERPAPI_API_KEY")
        self.google_url = os.getenv("GOOGLE_FLIGHTS_API")

    def check_flights(self, origin_city_code, destination_city_code,
                      from_time, to_time):

        params = {
            "engine": "google_flights",
            "departure_id": origin_city_code,
            "arrival_id": destination_city_code,
            "outbound_date": from_time,
            "return_date": to_time,
            "type": "1",
            "adults": "1",
            "currency": "GBP"
        }

        client = serpapi.Client(api_key=self.api_key)
        try:
            result= client.search(params)
            return result
        except serpapi.exceptions.HTTPError as err:
            print(err.response.json().get("error"))
