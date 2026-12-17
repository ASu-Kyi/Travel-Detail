from dotenv import load_dotenv
import os
import serpapi


class FlightSearch:
    #This class is responsible for talking to the Flight Search API.
    def __init__(self):
        load_dotenv()
        self.api_key = os.getenv("SERPAPI_API_KEY")
        self.google_url = os.getenv("GOOGLE_FLIGHTS_API")

    def check_flights(self, origin_city_code, destination_city_code,
                      from_time,
                      to_time,
                      is_direct=True):

        params = {
            "engine": "google_flights",
            "departure_id": origin_city_code,
            "arrival_id": destination_city_code,
            "stops": "",
            "outbound_date": from_time.strftime("%Y-%m-%d"),
            "return_date": to_time.strftime("%Y-%m-%d"),
            "type": "1",
            "adults": "1",
            "currency": "GBP"
        }
        if is_direct:
            params["stops"] = 1
        else:
            params["stops"] = 0

        client = serpapi.Client(api_key=self.api_key)
        try:
            result= client.search(params)
            return result
        except serpapi.exceptions.HTTPError as err:
            print(err.response.json().get("error"))
