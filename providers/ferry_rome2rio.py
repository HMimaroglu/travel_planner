from . import BaseProvider
from typing import Dict, Optional
import random

class FerryProvider(BaseProvider):
    def search(self, origin: str, destination: str, departure_date: str, return_date: Optional[str] = None, passengers: int = 1) -> Dict:
        cache_key = self._get_cache_key(origin, destination, departure_date, return_date, passengers)
        
        if cache_key in self.cache:
            return self.cache[cache_key]
        
        self._simulate_delay()
        
        ferry_routes = self._generate_mock_ferries(origin, destination, departure_date, passengers)
        
        result = {
            'transport_type': 'ferries',
            'search_params': {
                'origin': origin,
                'destination': destination,
                'departure_date': departure_date,
                'return_date': return_date,
                'passengers': passengers
            },
            'outbound': ferry_routes,
            'return': []
        }
        
        if return_date:
            return_routes = self._generate_mock_ferries(destination, origin, return_date, passengers)
            result['return'] = return_routes
        
        self.cache[cache_key] = result
        return result
    
    def _generate_mock_ferries(self, origin: str, destination: str, date: str, passengers: int) -> list:
        ferries = []
        operators = ['SeaLink Express', 'Island Hopper', 'Coastal Cruiser', 'Ferry Demo Line']
        
        for i in range(random.randint(1, 4)):
            base_price = random.randint(35, 180)
            travel_time = random.randint(2, 12)
            
            ferry = {
                'operator': random.choice(operators),
                'vessel_name': f"M/V {random.choice(['Seahawk', 'Islander', 'Coastal Star', 'Wave Rider'])}",
                'origin': origin,
                'destination': destination,
                'departure_time': f"{random.randint(6, 20):02d}:{random.randint(0, 59):02d}",
                'arrival_time': f"{(random.randint(6, 20) + travel_time) % 24:02d}:{random.randint(0, 59):02d}",
                'duration': f"{travel_time}h {random.randint(0, 59)}m",
                'price': round(base_price * passengers * random.uniform(0.9, 1.4), 2),
                'currency': 'USD',
                'passenger_type': random.choice(['Foot Passenger', 'Vehicle + Passenger']),
                'deck_class': random.choice(['Economy', 'Premium', 'VIP Lounge']),
                'amenities': random.sample(['Restaurant', 'Duty Free', 'WiFi', 'Observation Deck', 'Car Deck'], random.randint(2, 4)),
                'weather_dependent': random.choice([True, False])
            }
            ferries.append(ferry)
        
        return sorted(ferries, key=lambda x: x['price'])