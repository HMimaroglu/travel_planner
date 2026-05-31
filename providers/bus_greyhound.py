from . import BaseProvider
from typing import Dict, Optional
import random

class BusProvider(BaseProvider):
    def search(self, origin: str, destination: str, departure_date: str, return_date: Optional[str] = None, passengers: int = 1) -> Dict:
        cache_key = self._get_cache_key(origin, destination, departure_date, return_date, passengers)
        
        if cache_key in self.cache:
            return self.cache[cache_key]
        
        self._simulate_delay()
        
        bus_routes = self._generate_mock_buses(origin, destination, departure_date, passengers)
        
        result = {
            'transport_type': 'buses',
            'search_params': {
                'origin': origin,
                'destination': destination,
                'departure_date': departure_date,
                'return_date': return_date,
                'passengers': passengers
            },
            'outbound': bus_routes,
            'return': []
        }
        
        if return_date:
            return_routes = self._generate_mock_buses(destination, origin, return_date, passengers)
            result['return'] = return_routes
        
        self.cache[cache_key] = result
        return result
    
    def _generate_mock_buses(self, origin: str, destination: str, date: str, passengers: int) -> list:
        buses = []
        operators = ['MockBus Lines', 'Demo Express', 'Test Transport', 'Sample Shuttle']
        
        for i in range(random.randint(4, 8)):
            base_price = random.randint(25, 120)
            travel_time = random.randint(4, 20)
            
            bus = {
                'operator': random.choice(operators),
                'route_number': f"Route {random.randint(100, 999)}",
                'origin': origin,
                'destination': destination,
                'departure_time': f"{random.randint(5, 23):02d}:{random.randint(0, 59):02d}",
                'arrival_time': f"{(random.randint(5, 23) + travel_time) % 24:02d}:{random.randint(0, 59):02d}",
                'duration': f"{travel_time}h {random.randint(0, 59)}m",
                'price': round(base_price * passengers * random.uniform(0.8, 1.2), 2),
                'currency': 'USD',
                'bus_type': random.choice(['Standard', 'Express', 'Premium', 'Sleeper']),
                'stops': random.randint(2, 8),
                'amenities': random.sample(['WiFi', 'Restroom', 'AC', 'Reclining Seats', 'USB Charging'], random.randint(2, 5)),
                'baggage_included': random.choice([True, False])
            }
            buses.append(bus)
        
        return sorted(buses, key=lambda x: x['price'])