from datetime import date
from app import dates_overlap, rental_days


result = rental_days(date(2024, 1, 1), date(2024, 1, 10)) + 1
print(f"Rental days: {result}")