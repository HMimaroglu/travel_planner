from . import BaseProvider
from typing import Dict, Optional
import random

class DrivingProvider(BaseProvider):
    def search(self, origin: str, destination: str, departure_date: str, return_date: Optional[str] = None, passengers: int = 1) -> Dict:
        cache_key = self._get_cache_key(origin, destination, departure_date, return_date, passengers)
        
        if cache_key in self.cache:
            return self.cache[cache_key]
        
        self._simulate_delay()
        
        driving_options = self._generate_mock_driving_costs(origin, destination, passengers)
        
        result = {
            'transport_type': 'driving',
            'search_params': {
                'origin': origin,
                'destination': destination,
                'departure_date': departure_date,
                'return_date': return_date,
                'passengers': passengers
            },
            'options': driving_options
        }
        
        self.cache[cache_key] = result
        return result
    
    def _generate_mock_driving_costs(self, origin: str, destination: str, passengers: int) -> list:
        options = []
        
        # Simulate different route options
        routes = [
            {'name': 'Fastest Route', 'type': 'highway'},
            {'name': 'Most Economical', 'type': 'mixed'},
            {'name': 'Scenic Route', 'type': 'local'}
        ]
        
        base_distance = random.randint(50, 800)  # miles
        fuel_price_per_gallon = random.uniform(3.20, 4.50)
        
        for route in routes:
            distance_variation = random.uniform(0.9, 1.3)
            actual_distance = base_distance * distance_variation
            
            # Calculate fuel cost (assuming 25 MPG average)
            fuel_needed = actual_distance / 25
            fuel_cost = fuel_needed * fuel_price_per_gallon
            
            # Add tolls for highway routes
            toll_cost = random.uniform(10, 45) if route['type'] == 'highway' else 0
            
            # Parking estimate
            parking_cost = random.uniform(0, 25)
            
            total_cost = fuel_cost + toll_cost + parking_cost
            
            driving_time = actual_distance / random.randint(45, 70)  # mph
            
            option = {
                'route_name': route['name'],
                'route_type': route['type'],
                'origin': origin,
                'destination': destination,
                'distance': f"{actual_distance:.1f} miles",
                'estimated_time': f"{int(driving_time)}h {int((driving_time % 1) * 60)}m",
                'fuel_cost': round(fuel_cost, 2),
                'toll_cost': round(toll_cost, 2),
                'parking_cost': round(parking_cost, 2),
                'total_cost': round(total_cost, 2),
                'currency': 'USD',
                'fuel_consumption': f"{fuel_needed:.1f} gallons",
                'cost_per_passenger': round(total_cost / passengers, 2) if passengers > 1 else round(total_cost, 2),
                'emissions': f"{fuel_needed * 19.6:.1f} lbs CO2",  # ~19.6 lbs CO2 per gallon
                'vehicle_type': 'Personal Car'
            }
            options.append(option)
        
        return sorted(options, key=lambda x: x['total_cost'])