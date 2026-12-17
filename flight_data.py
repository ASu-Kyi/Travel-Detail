
class FlightData:
    #This class is responsible for structuring the flight data.
    def __init__(self, price, origin_airport, destination_airport, out_date, return_date, stops):
        self.price = price
        self.origin_airport = origin_airport
        self.destination_airport = destination_airport
        self.out_date = out_date
        self.return_date = return_date
        self.stops = stops

def find_cheapest_flight(data, return_date):
    if data is None or (not data.get("best_flights") and not data.get("cheapest_flights")):
        print("No flight data")
        price = "N/A"
        origin_airport = "N/A"
        destination_airport = "N/A"
        out_date = "N/A"
        return_date = "N/A"
        stops = "N/A"
        return FlightData(price, origin_airport, destination_airport, out_date, return_date, stops)

    # Combines best_flights and other_flights into one list
    all_flights = data.get("best_flights", []) + data.get("cheapest_flights", [])

    # Data from the first flight in the list
    frist_flight = all_flights[0]
    lowest_price = frist_flight["price"]
    nr_stops = len(frist_flight["flights"]) - 1
    if nr_stops == 0:
        stops = "1"
    else:
        stops = "0"
    origin = frist_flight["flights"][0]["departure_airport"]["id"]
    destination = frist_flight["flights"][-1]["arrival_airport"]["id"]
    out_date = frist_flight["flights"][0]["departure_airport"]["time"].split(" ")[0]

    # Initialize FlightData with the first flight for comparsion
    cheapest_flight = FlightData(lowest_price, origin, destination, out_date, return_date, stops)

    for flight in all_flights:
        # print(f"fling in all flights: {flight}")
        try:
            price = flight["price"]
        except KeyError:
            print("--No price available for flight---")
            continue
        if price < lowest_price:
            lowest_price = price
            origin = flight["flights"][0]["departure_airport"]["id"]
            destination = flight["flights"][-1]["arrival_airport"]["id"]
            out_date = flight["flights"][0]["departure_airport"]["time"].split("")[0]
            cheapest_flight = FlightData(lowest_price, origin, destination, out_date, return_date, stops)
            # print(f"Lowest price to {destination} is GBP {lowest_price}")

    return cheapest_flight
