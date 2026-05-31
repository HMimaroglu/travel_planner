# Travel Planner

A comprehensive travel planning application built with Flask that compares multiple transportation options including flights, trains, buses, ferries, and driving costs.

## Features

- **Multi-Modal Transportation Search**: Compare flights, trains, buses, ferries, and driving options
- **Smart Caching**: 6-hour TTL cache for identical searches to improve performance
- **Responsive Design**: Modern, mobile-friendly interface
- **Mock Data Providers**: Realistic simulation of travel booking APIs
- **Comprehensive Testing**: Full pytest test suite with mocking
- **Docker Support**: Containerized deployment ready

## Transportation Options

### ✈️ Flights
- Multiple airline options
- Various booking classes (Economy, Premium, Business)
- Flight duration and stops information
- Aircraft type details

### 🚂 Trains
- Regional and express services
- Seat type options (Coach, Business, First Class)
- Amenities information (WiFi, Food Service, Power Outlets)
- Realistic travel times

### 🚌 Buses
- Multiple operators and route types
- Various bus types (Standard, Express, Premium, Sleeper)
- Baggage and amenities information
- Stop count and duration details

### ⛴️ Ferries
- Vessel information and operators
- Passenger and vehicle options
- Deck class selections
- Weather dependency indicators

### 🚗 Driving
- Multiple route options (Fastest, Most Economical, Scenic)
- Fuel cost calculations
- Toll and parking estimates
- Environmental impact (CO2 emissions)
- Cost per passenger calculations

## Installation

### Local Development

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd travel_planner
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\\Scripts\\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

   The application will be available at `http://localhost:5000`

### Docker Deployment

1. **Build the Docker image**
   ```bash
   docker build -t travel-planner .
   ```

2. **Run the container**
   ```bash
   docker run -p 5000:5000 travel-planner
   ```

## Usage

1. **Navigate to the homepage** at `http://localhost:5000`
2. **Fill in the search form**:
   - Origin and destination cities
   - Departure date (required)
   - Return date (optional)
   - Number of passengers
3. **Click "Search All Options"** to compare all transportation methods
4. **View results** sorted by price for each transportation type

## API Endpoints

- `GET /` - Homepage with search form
- `POST /search` - Search endpoint (JSON)
- `GET /results` - Results page

### Search API Example

```bash
curl -X POST http://localhost:5000/search \
  -H "Content-Type: application/json" \
  -d '{
    "origin": "New York",
    "destination": "Boston",
    "departure_date": "2024-12-01",
    "passengers": 2
  }'
```

## Testing

Run the test suite:

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest tests/test_providers.py

# Run with coverage
pytest --cov=providers tests/
```

## Architecture

### Project Structure
```
travel_planner/
├── app.py                 # Flask application entry point
├── routes.py              # Route definitions
├── providers/             # Transportation provider modules
│   ├── __init__.py       # Base provider class
│   ├── flights_skiplagged.py
│   ├── train_amtrak.py
│   ├── bus_greyhound.py
│   ├── ferry_rome2rio.py
│   └── driving_cost.py
├── templates/             # HTML templates
│   ├── base.html
│   ├── index.html
│   └── results.html
├── static/
│   └── styles.css         # CSS styling
├── tests/
│   └── test_providers.py  # Unit tests
├── requirements.txt       # Python dependencies
├── Dockerfile            # Container configuration
└── README.md             # This file
```

### Key Components

1. **BaseProvider**: Abstract base class for all transportation providers
2. **Caching Layer**: TTLCache implementation for performance optimization
3. **Mock Data Generation**: Realistic simulation of travel booking APIs
4. **Responsive Frontend**: Modern JavaScript and CSS for user interaction

## Configuration

### Environment Variables

- `SECRET_KEY`: Flask secret key (defaults to 'dev-secret-key')
- `FLASK_ENV`: Environment mode (development/production)

### Cache Configuration

- **TTL**: 6 hours (21600 seconds)
- **Max Size**: 100 cached searches
- **Implementation**: Thread-safe TTLCache

## Contributing

1. **Fork the repository**
2. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature
   ```
3. **Make your changes**
4. **Add tests** for new functionality
5. **Run the test suite**
   ```bash
   pytest
   ```
6. **Submit a pull request**

## Security Considerations

- Input validation on all search parameters
- No external API calls in current implementation
- Secure defaults for Flask configuration
- Non-root user in Docker container

## Future Enhancements

- **Real API Integration**: Connect to actual travel booking APIs
- **User Authentication**: Save searches and preferences
- **Price Alerts**: Notify users of price changes
- **Advanced Filtering**: Filter by time, duration, stops, etc.
- **Booking Integration**: Direct booking capabilities
- **Multi-City Support**: Complex itinerary planning

## License

This project is a demonstration application. Please ensure compliance with terms of service of any real travel booking APIs before production use.

## Support

For issues and questions, please open an issue in the repository.