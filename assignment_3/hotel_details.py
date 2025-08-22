from pydantic import BaseModel


class HotelGrand(BaseModel):
    name: str = "The Grand Hotel"
    owner: str = "Ms. Jane Doe"
    total_rooms: int = 150
    special_guest_rooms: int = 10
    amenities: list[str] = ["Rooftop Cafe", "Conference Hall", "Spa"]
    contact_email: str = "info@thegrandhotel.com"
    phone_number: str = "555-5678"

class HotelSannata(BaseModel):
    name: str = "Hotel Sannata"
    owner: str = "Mr. Ratan Lal"
    total_rooms: int = 200
    special_guest_rooms: int = 20
    amenities: list[str] = ["Swimming Pool", "Gym", "Restaurant", "Ballroom"]
    contact_email: str = "contact@hotelsannata.com"
    phone_number: str = "555-1234"

class HotelParkview(BaseModel):
    name: str = "Parkview Suites"
    owner: str = "Mrs. Sarah Chen"
    total_rooms: int = 120
    special_guest_rooms: int = 5
    amenities: list[str] = ["Free Breakfast", "Laundry Service", "Business Center"]
    contact_email: str = "reservations@parkview.com"
    phone_number: str = "555-9012"