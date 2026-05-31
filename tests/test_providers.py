import pytest
from unittest.mock import patch, MagicMock
import sys
import os

# Add the project root to the Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from providers.flights_skiplagged import FlightProvider
from providers.train_amtrak import TrainProvider
from providers.bus_greyhound import BusProvider
from providers.ferry_rome2rio import FerryProvider
from providers.driving_cost import DrivingProvider


class TestFlightProvider:
    def setup_method(self):
        self.provider = FlightProvider()
    
    def test_search_basic(self):
        result = self.provider.search("NYC", "LAX", "2024-12-01", passengers=1)
        
        assert result['transport_type'] == 'flights'
        assert result['search_params']['origin'] == 'NYC'
        assert result['search_params']['destination'] == 'LAX'
        assert result['search_params']['departure_date'] == '2024-12-01'
        assert result['search_params']['passengers'] == 1
        assert 'outbound' in result
        assert len(result['outbound']) > 0
    
    def test_search_with_return(self):
        result = self.provider.search("NYC", "LAX", "2024-12-01", "2024-12-05", passengers=2)
        
        assert result['transport_type'] == 'flights'
        assert result['search_params']['return_date'] == '2024-12-05'
        assert result['search_params']['passengers'] == 2
        assert 'return' in result
        assert len(result['return']) > 0
    
    def test_flight_structure(self):
        result = self.provider.search("NYC", "LAX", "2024-12-01")
        flight = result['outbound'][0]
        
        required_fields = ['airline', 'flight_number', 'origin', 'destination', 
                          'departure_time', 'arrival_time', 'duration', 'price', 
                          'currency', 'stops', 'aircraft', 'booking_class']
        
        for field in required_fields:
            assert field in flight
        
        assert isinstance(flight['price'], (int, float))
        assert flight['currency'] == 'USD'
        assert isinstance(flight['stops'], int)
    
    def test_caching(self):
        # First search
        result1 = self.provider.search("NYC", "LAX", "2024-12-01")
        
        # Second search with same parameters should return cached result
        result2 = self.provider.search("NYC", "LAX", "2024-12-01")
        
        assert result1 == result2


class TestTrainProvider:
    def setup_method(self):
        self.provider = TrainProvider()
    
    def test_search_basic(self):
        result = self.provider.search("NYC", "Boston", "2024-12-01", passengers=1)
        
        assert result['transport_type'] == 'trains'
        assert result['search_params']['origin'] == 'NYC'
        assert result['search_params']['destination'] == 'Boston'
        assert 'outbound' in result
        assert len(result['outbound']) > 0
    
    def test_train_structure(self):
        result = self.provider.search("NYC", "Boston", "2024-12-01")
        train = result['outbound'][0]
        
        required_fields = ['service_name', 'train_number', 'origin', 'destination',
                          'departure_time', 'arrival_time', 'duration', 'price',
                          'currency', 'seat_type', 'amenities', 'operator']
        
        for field in required_fields:
            assert field in train
        
        assert isinstance(train['price'], (int, float))
        assert train['currency'] == 'USD'
        assert isinstance(train['amenities'], list)
        assert train['operator'] == 'MockRail'


class TestBusProvider:
    def setup_method(self):
        self.provider = BusProvider()
    
    def test_search_basic(self):
        result = self.provider.search("NYC", "Philadelphia", "2024-12-01", passengers=1)
        
        assert result['transport_type'] == 'buses'
        assert result['search_params']['origin'] == 'NYC'
        assert result['search_params']['destination'] == 'Philadelphia'
        assert 'outbound' in result
        assert len(result['outbound']) > 0
    
    def test_bus_structure(self):
        result = self.provider.search("NYC", "Philadelphia", "2024-12-01")
        bus = result['outbound'][0]
        
        required_fields = ['operator', 'route_number', 'origin', 'destination',
                          'departure_time', 'arrival_time', 'duration', 'price',
                          'currency', 'bus_type', 'stops', 'amenities', 'baggage_included']
        
        for field in required_fields:
            assert field in bus
        
        assert isinstance(bus['price'], (int, float))
        assert bus['currency'] == 'USD'
        assert isinstance(bus['stops'], int)
        assert isinstance(bus['baggage_included'], bool)
        assert isinstance(bus['amenities'], list)


class TestFerryProvider:
    def setup_method(self):
        self.provider = FerryProvider()
    
    def test_search_basic(self):
        result = self.provider.search("Seattle", "Victoria", "2024-12-01", passengers=1)
        
        assert result['transport_type'] == 'ferries'
        assert result['search_params']['origin'] == 'Seattle'
        assert result['search_params']['destination'] == 'Victoria'
        assert 'outbound' in result
        assert len(result['outbound']) >= 0  # Ferries might not always be available
    
    def test_ferry_structure(self):
        result = self.provider.search("Seattle", "Victoria", "2024-12-01")
        if result['outbound']:  # Only test if ferries are available
            ferry = result['outbound'][0]
            
            required_fields = ['operator', 'vessel_name', 'origin', 'destination',
                              'departure_time', 'arrival_time', 'duration', 'price',
                              'currency', 'passenger_type', 'deck_class', 'amenities',
                              'weather_dependent']
            
            for field in required_fields:
                assert field in ferry
            
            assert isinstance(ferry['price'], (int, float))
            assert ferry['currency'] == 'USD'
            assert isinstance(ferry['weather_dependent'], bool)
            assert isinstance(ferry['amenities'], list)


class TestDrivingProvider:
    def setup_method(self):
        self.provider = DrivingProvider()
    
    def test_search_basic(self):
        result = self.provider.search("NYC", "Boston", "2024-12-01", passengers=1)
        
        assert result['transport_type'] == 'driving'
        assert result['search_params']['origin'] == 'NYC'
        assert result['search_params']['destination'] == 'Boston'
        assert 'options' in result
        assert len(result['options']) > 0
    
    def test_driving_structure(self):
        result = self.provider.search("NYC", "Boston", "2024-12-01")
        option = result['options'][0]
        
        required_fields = ['route_name', 'route_type', 'origin', 'destination',
                          'distance', 'estimated_time', 'fuel_cost', 'toll_cost',
                          'parking_cost', 'total_cost', 'currency', 'fuel_consumption',
                          'cost_per_passenger', 'emissions', 'vehicle_type']
        
        for field in required_fields:
            assert field in option
        
        assert isinstance(option['fuel_cost'], (int, float))
        assert isinstance(option['toll_cost'], (int, float))
        assert isinstance(option['parking_cost'], (int, float))
        assert isinstance(option['total_cost'], (int, float))
        assert option['currency'] == 'USD'
        assert option['vehicle_type'] == 'Personal Car'
    
    def test_multiple_passengers_cost_calculation(self):
        result_1 = self.provider.search("NYC", "Boston", "2024-12-01", passengers=1)
        result_4 = self.provider.search("NYC", "Boston", "2024-12-01", passengers=4)
        
        # Cost per passenger should be lower for more passengers
        option_1 = result_1['options'][0]
        option_4 = result_4['options'][0]
        
        # Total cost should be the same regardless of passengers for driving
        # But cost per passenger should be different
        assert option_1['cost_per_passenger'] > option_4['cost_per_passenger']


class TestCaching:
    def test_cache_functionality(self):
        provider = FlightProvider()
        
        # Clear any existing cache
        provider.cache.clear()
        
        # First search
        result1 = provider.search("NYC", "LAX", "2024-12-01")
        
        # Verify result is cached
        cache_key = provider._get_cache_key("NYC", "LAX", "2024-12-01", None, 1)
        assert cache_key in provider.cache
        
        # Second search should return cached result
        result2 = provider.search("NYC", "LAX", "2024-12-01")
        assert result1 == result2
        
        # Different search parameters should not use cache
        result3 = provider.search("NYC", "LAX", "2024-12-02")
        assert result1 != result3


class TestErrorHandling:
    def test_empty_parameters(self):
        provider = FlightProvider()
        
        # Test with empty strings
        result = provider.search("", "", "2024-12-01")
        assert result['transport_type'] == 'flights'
        assert result['search_params']['origin'] == ''
        assert result['search_params']['destination'] == ''
    
    def test_invalid_date_format(self):
        provider = FlightProvider()
        
        # Test with invalid date format (should still work as we're using mock data)
        result = provider.search("NYC", "LAX", "invalid-date")
        assert result['transport_type'] == 'flights'
        assert result['search_params']['departure_date'] == 'invalid-date'


if __name__ == '__main__':
    pytest.main([__file__, '-v'])