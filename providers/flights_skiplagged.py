from . import BaseProvider
from typing import Dict, Optional
import random

class FlightProvider(BaseProvider):
    def search(self, origin: str, destination: str, departure_date: str, return_date: Optional[str] = None, passengers: int = 1) -> Dict:
        cache_key = self._get_cache_key(origin, destination, departure_date, return_date, passengers)
        
        if cache_key in self.cache:
            return self.cache[cache_key]
        
        self._simulate_delay()
        
        outbound_flights = self._generate_mock_flights(origin, destination, departure_date, passengers)
        
        result = {
            'transport_type': 'flights',
            'search_params': {
                'origin': origin,
                'destination': destination,
                'departure_date': departure_date,
                'return_date': return_date,
                'passengers': passengers
            },
            'outbound': outbound_flights,
            'return': []
        }
        
        if return_date:
            return_flights = self._generate_mock_flights(destination, origin, return_date, passengers)
            result['return'] = return_flights
        
        self.cache[cache_key] = result
        return result
    
    def _generate_mock_flights(self, origin: str, destination: str, date: str, passengers: int) -> list:
        flights = []
        airlines = ['MockAir', 'SkyDemo', 'AirTest', 'FlightSim']
        
        for i in range(random.randint(3, 8)):
            base_price = random.randint(150, 800)
            flight_time = random.randint(1, 15)
            
            flight = {
                'airline': random.choice(airlines),
                'flight_number': f"{random.choice(['MA', 'SD', 'AT', 'FS'])}{random.randint(100, 999)}",
                'origin': origin,
                'destination': destination,
                'departure_time': f"{random.randint(5, 23):02d}:{random.randint(0, 59):02d}",
                'arrival_time': f"{(random.randint(5, 23) + flight_time) % 24:02d}:{random.randint(0, 59):02d}",
                'duration': f"{flight_time}h {random.randint(0, 59)}m",
                'price': round(base_price * passengers * random.uniform(0.8, 1.4), 2),
                'currency': 'USD',
                'stops': random.randint(0, 2),
                'aircraft': random.choice(['Boeing 737', 'Airbus A320', 'Boeing 777', 'Airbus A330']),
                'booking_class': random.choice(['Economy', 'Premium Economy', 'Business'])
            }
            flights.append(flight)
        
        return sorted(flights, key=lambda x: x['price'])