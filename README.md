# Weather Forecasting System

A Django web app that shows current weather and a 5-day forecast for any searched city, using the OpenWeather API.

**Tech:** Python, Django, OpenWeather API

## Setup
1. Get a free API key at https://openweathermap.org/api
2. Install and configure:
```bash
pip install -r requirements.txt
cp .env.example .env      # then paste your API key into .env
python manage.py migrate
python manage.py runserver
```
3. Open http://127.0.0.1:8000 and search for a city.

## Features
- Current temperature, feels-like, humidity and wind
- 5-day forecast with daily min/max and conditions
- Friendly error messages for unknown cities or a bad API key
- Responsive layout for phone and desktop

## Notes
The API key is read from `.env` and is never committed to Git.
