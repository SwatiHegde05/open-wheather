from collections import defaultdict
from datetime import datetime

import requests
from django.conf import settings
from django.shortcuts import render

BASE = "https://api.openweathermap.org/data/2.5"


def _get(endpoint, city):
    resp = requests.get(
        f"{BASE}/{endpoint}",
        params={"q": city, "appid": settings.OPENWEATHER_API_KEY, "units": "metric"},
        timeout=10,
    )
    if resp.status_code == 404:
        raise ValueError(f'Could not find "{city}". Check the spelling and try again.')
    if resp.status_code == 401:
        raise ValueError("Invalid API key. Set OPENWEATHER_API_KEY in your .env file.")
    resp.raise_for_status()
    return resp.json()


def _daily_summary(forecast):
    """Collapse the 3-hourly forecast into one entry per day."""
    days = defaultdict(list)
    for item in forecast["list"]:
        days[item["dt_txt"].split(" ")[0]].append(item)

    summary = []
    for date, items in list(days.items())[:5]:
        midday = min(items, key=lambda i: abs(int(i["dt_txt"][11:13]) - 12))
        summary.append({
            "day": datetime.strptime(date, "%Y-%m-%d").strftime("%a, %d %b"),
            "min": round(min(i["main"]["temp_min"] for i in items)),
            "max": round(max(i["main"]["temp_max"] for i in items)),
            "description": midday["weather"][0]["description"].title(),
            "icon": midday["weather"][0]["icon"],
        })
    return summary


def index(request):
    context = {"city": "", "current": None, "days": None, "error": None}
    city = request.GET.get("city", "").strip()

    if city:
        context["city"] = city
        try:
            current = _get("weather", city)
            forecast = _get("forecast", city)
            context["current"] = {
                "name": current["name"],
                "country": current["sys"]["country"],
                "temp": round(current["main"]["temp"]),
                "feels_like": round(current["main"]["feels_like"]),
                "humidity": current["main"]["humidity"],
                "wind": current["wind"]["speed"],
                "description": current["weather"][0]["description"].title(),
                "icon": current["weather"][0]["icon"],
            }
            context["days"] = _daily_summary(forecast)
        except ValueError as e:
            context["error"] = str(e)
        except requests.RequestException:
            context["error"] = "Weather service is unavailable. Please try again shortly."

    return render(request, "forecast/index.html", context)
