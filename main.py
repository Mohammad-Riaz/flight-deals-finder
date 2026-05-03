#This file will need to use the DataManager,FlightSearch, FlightData, NotificationManager classes to achieve the program requirements.
import requests_cache
from pprint import pprint
from data_manager import DataManager
from flight_search import FlightSearch
from datetime import datetime, timedelta
from flight_data import find_cheapest_flight
from notification_manager import NotificationManager



# ==================== Conserve requests and preserve your free plan ====================
requests_cache.install_cache(
    "flight_cache",
    urls_expire_after={
        "*.sheety.co*": requests_cache.DO_NOT_CACHE,
        "*": 3600,
    }
)

# ==================== Setup ====================
data_manager = DataManager()
sheet_data = data_manager.get_destination()
pprint(sheet_data)
flight_search = FlightSearch()
notification_manager = NotificationManager()

# ==================== Set the Dates and Origin ====================
tomorrow = datetime.now()
six_month_from_today = tomorrow + timedelta(days=6*30)
# origin airport
ORIGIN_IATA_CODE = 'LHR'

# ==================== Search all destinations and find cheap flights ====================
for destination in sheet_data:
    flights = flight_search.check_flights(
        origin_city_code=ORIGIN_IATA_CODE,
        destination_city_code=destination["iataCode"],
        from_time=tomorrow,
        to_time=six_month_from_today
    )
    # print(flights)

    cheapest_flight = find_cheapest_flight(flights, six_month_from_today)
    print(f"{destination["city"]}: GBP {cheapest_flight.price}")

    if cheapest_flight.price != "N/A" and cheapest_flight.price < destination["lowestPrice"]:
        print(f"Lower price flight found to {destination["city"]}!")
        data_manager.update_lowest_price(row_id=destination["id"], new_price=cheapest_flight.price)
        notification_manager.send_whatsapp_message(
            message_body=f"Low price alert! Only GBP {cheapest_flight.price} to fly "
                         f"from {cheapest_flight.origin_airport} to {cheapest_flight.destination_airport}, "
                         f"on {cheapest_flight.out_date} until {cheapest_flight.return_date}."
        )
