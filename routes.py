from flask import render_template, request, jsonify
from datetime import datetime
import asyncio
from providers.flights_skiplagged import FlightProvider
from providers.train_amtrak import TrainProvider
from providers.bus_greyhound import BusProvider
from providers.ferry_rome2rio import FerryProvider
from providers.driving_cost import DrivingProvider

def register_routes(app):
    
    @app.route('/')
    def index():
        return render_template('index.html')
    
    @app.route('/search', methods=['POST'])
    def search():
        data = request.json
        origin = data.get('origin')
        destination = data.get('destination')
        departure_date = data.get('departure_date')
        return_date = data.get('return_date')
        passengers = data.get('passengers', 1)
        
        if not all([origin, destination, departure_date]):
            return jsonify({'error': 'Missing required fields'}), 400
        
        providers = {
            'flights': FlightProvider(),
            'trains': TrainProvider(),
            'buses': BusProvider(),
            'ferries': FerryProvider(),
            'driving': DrivingProvider()
        }
        
        results = {}
        for provider_name, provider in providers.items():
            try:
                result = provider.search(origin, destination, departure_date, return_date, passengers)
                results[provider_name] = result
            except Exception as e:
                results[provider_name] = {'error': str(e)}
        
        return jsonify(results)
    
    @app.route('/results')
    def results():
        return render_template('results.html')