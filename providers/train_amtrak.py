from . import BaseProvider
from typing import Dict, Optional
import random

class TrainProvider(BaseProvider):
    def search(self, origin: str, destination: str, departure_date: str, return_date: Optional[str] = None, passengers: int = 1) -> Dict:
        cache_key = self._get_cache_key(origin, destination, departure_date, return_date, passengers)
        
        if cache_key in self.cache:
            return self.cache[cache_key]
        
        self._simulate_delay()
        
        train_routes = self._generate_mock_trains(origin, destination, departure_date, passengers)
        
        result = {
            'transport_type': 'trains',
            'search_params': {
                'origin': origin,
                'destination': destination,
                'departure_date': departure_date,
                'return_date': return_date,
                'passengers': passengers
            },
            'outbound': train_routes,
            'return': []
        }
        
        if return_date:
            return_routes = self._generate_mock_trains(destination, origin, return_date, passengers)
            result['return'] = return_routes
        
        self.cache[cache_key] = result
        return result
    
    def _generate_mock_trains(self, origin: str, destination: str, date: str, passengers: int) -> list:
        trains = []
        train_names = ['Express Line', 'Regional Service', 'High Speed Rail', 'Intercity Connect']
        
        for i in range(random.randint(2, 5)):
            base_price = random.randint(45, 200)
            travel_time = random.randint(3, 18)
            
            train = {
                'service_name': random.choice(train_names),
                'train_number': f"TR{random.randint(100, 999)}",
                'origin': origin,
                'destination': destination,
                'departure_time': f"{random.randint(6, 22):02d}:{random.randint(0, 59):02d}",
                'arrival_time': f"{(random.randint(6, 22) + travel_time) % 24:02d}:{random.randint(0, 59):02d}",
                'duration': f"{travel_time}h {random.randint(0, 59)}m",
                'price': round(base_price * passengers * random.uniform(0.9, 1.3), 2),
                'currency': 'USD',
                'seat_type': random.choice(['Coach', 'Business', 'First Class']),
                'amenities': random.sample(['WiFi', 'Food Service', 'Power Outlets', 'Reclining Seats'], random.randint(2, 4)),
                'operator': 'MockRail'
            }
            trains.append(train)
        
        return sorted(trains, key=lambda x: x['price'])