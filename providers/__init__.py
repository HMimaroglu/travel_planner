from abc import ABC, abstractmethod
from typing import Dict, List, Optional
from datetime import datetime
import random
from cachetools import TTLCache
import time

class BaseProvider(ABC):
    def __init__(self):
        self.cache = TTLCache(maxsize=100, ttl=21600)  # 6 hours
    
    def _get_cache_key(self, origin: str, destination: str, departure_date: str, return_date: Optional[str], passengers: int) -> str:
        return f"{origin}:{destination}:{departure_date}:{return_date}:{passengers}"
    
    @abstractmethod
    def search(self, origin: str, destination: str, departure_date: str, return_date: Optional[str] = None, passengers: int = 1) -> Dict:
        pass
    
    def _simulate_delay(self):
        time.sleep(random.uniform(0.5, 2.0))
    
    def _generate_mock_results(self, transport_type: str, origin: str, destination: str, count: int = 3) -> List[Dict]:
        results = []
        base_price = random.randint(50, 500)
        
        for i in range(count):
            price_variation = random.uniform(0.8, 1.5)
            duration_hours = random.randint(2, 24)
            
            result = {
                'provider': transport_type,
                'origin': origin,
                'destination': destination,
                'price': round(base_price * price_variation, 2),
                'currency': 'USD',
                'duration': f"{duration_hours}h {random.randint(0, 59)}m",
                'departure_time': f"{random.randint(6, 22):02d}:{random.randint(0, 59):02d}",
                'arrival_time': f"{(random.randint(6, 22) + duration_hours) % 24:02d}:{random.randint(0, 59):02d}",
                'provider_name': f"Mock {transport_type.title()} #{i+1}"
            }
            results.append(result)
        
        return sorted(results, key=lambda x: x['price'])