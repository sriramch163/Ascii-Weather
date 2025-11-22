# ASCII Weather 🌤️

A fun weather application that displays current weather information with ASCII art and inspirational quotes.

## Features

- 🎨 **ASCII Art Weather**: Visual weather representation with ASCII art
- 🏛️ **Indian States & Cities**: Pre-loaded dropdown with major Indian cities
- 💬 **Inspirational Quotes**: Weather-themed quotes to brighten your day
- 🌡️ **Temperature Units**: Support for both Celsius and Fahrenheit
- 🚀 **Fast API**: Built with FastAPI for high performance
- 🌐 **Web Interface**: Interactive HTML form with state/city selection

## Quick Start

### Prerequisites

- Python 3.7+
- OpenWeatherMap API key (free at [openweathermap.org](https://openweathermap.org/api))

### Installation

1. **Clone or download the project**
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set your API key:**
   - Edit `run_weather.sh` and replace the API key with yours
   - Or set environment variable: `export OPENWEATHER_API_KEY="your_api_key_here"`

4. **Run the application:**
   ```bash
   # On Windows
   python main.py
   
   # On Linux/Mac
   ./run_weather.sh
   ```

## Usage

Once running, open your browser and visit:

```
http://localhost:8000/
```

You'll see an interactive web form where you can:
1. Select a state from the dropdown
2. Choose a city from that state
3. Click "Get Weather" to see the ASCII weather display

### Direct API Access

You can also access weather directly via URL:

- **Chennai weather:** `http://localhost:8000/weather?state=Tamil Nadu&city=Chennai`
- **Mumbai weather:** `http://localhost:8000/weather?state=Maharashtra&city=Mumbai`
- **Bangalore weather:** `http://localhost:8000/weather?state=Karnataka&city=Bangalore`

### Parameters

- `state` (required): Name of the Indian state
- `city` (required): Name of the city
- `units` (optional): `metric` (°C) or `imperial` (°F). Default: `metric`

## Sample Output

```
    ☀️ ☀️ ☀️ ☀️ ☀️
  ☀️             ☀️
☀️                 ☀️
  ☀️             ☀️
    ☀️ ☀️ ☀️ ☀️ ☀️

State       : Tamil Nadu
City        : Chennai
Condition   : Clear sky (Clear)
Temperature : 28°C
Feels like  : 31°C
Humidity    : 65%

"Every sunny day is a gift. Make the most of it!"
```

## Project Structure

```
ascii_weather/
├── app/
│   ├── __init__.py
│   ├── ascii_art.py      # ASCII art for different weather conditions
│   ├── ascii_weather.py  # Main weather logic
│   ├── display.py        # Display formatting and quotes
│   ├── helpers.py        # Utility functions
│   └── weather_service.py # OpenWeatherMap API integration
├── templates/
│   └── index.html        # Web interface template
├── main.py               # FastAPI application entry point
├── states_cities.json    # Indian states and cities data
├── requirements.txt      # Python dependencies
├── run_weather.sh       # Startup script
└── README.md           # This file
```

## API Endpoints

- `GET /` - Interactive web form for state/city selection
- `GET /weather?state={state}&city={city}&units={units}` - Get weather with ASCII art

## Dependencies

- **FastAPI** - Modern web framework
- **Uvicorn** - ASGI server
- **Requests** - HTTP library for API calls
- **Jinja2** - Template engine for HTML rendering

## Supported States & Cities

The app includes comprehensive data for all Indian states and union territories:

**States:** Andhra Pradesh, Arunachal Pradesh, Assam, Bihar, Chhattisgarh, Goa, Gujarat, Haryana, Himachal Pradesh, Jharkhand, Karnataka, Kerala, Madhya Pradesh, Maharashtra, Manipur, Meghalaya, Mizoram, Nagaland, Odisha, Punjab, Rajasthan, Sikkim, Tamil Nadu, Telangana, Tripura, Uttar Pradesh, Uttarakhand, West Bengal

**Union Territories:** Andaman and Nicobar Islands, Chandigarh, Dadra and Nagar Haveli and Daman and Diu, Delhi (NCT), Jammu and Kashmir, Ladakh, Lakshadweep, Puducherry

## License

This project is open source and available under the MIT License.

## Contributing

Feel free to submit issues and enhancement requests!