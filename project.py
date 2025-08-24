import requests
from datetime import datetime

def main():

    while True:

        location = input("Search for city: ")
        if location.isalpha():
            key = location_key(location)
            break
        else:
            print("Enter a valid location")

    while True:

        forecast_type = input("Type '1' for today's forecast, type '5' for five days' forecast: ")
        unit_type = input("Unit display - F/C: ").upper()

        if forecast_type == "1" and (unit_type == "F" or unit_type == "C"):
            forecast = one_day_forecast(key, unit_type)
            print(forecast)
            break

        elif forecast_type == "5" and (unit_type == "F" or unit_type == "C"):
            forecast = five_days_forecast(key, unit_type)
            for temp in forecast:
                print(temp)
            break

        else:
            print("Enter a valid input")


def location_key(location):
    url = "http://dataservice.accuweather.com/locations/v1/cities/search"
    params = {
        "apikey": "kcUZeS2FLjy7CFINT6qJyKiWJ6nlB7N3",
        "q": {location}
    }
    response = requests.get(url, params=params)
    location_data = response.json()
    key = (location_data[0]["Key"])
    return key


def one_day_forecast(key, unit_type):

    url = f"http://dataservice.accuweather.com/forecasts/v1/daily/1day/{key}"
    params = {
        "apikey": "kcUZeS2FLjy7CFINT6qJyKiWJ6nlB7N3",
        "language": "en"
    }
    response = requests.get(url, params=params)
    forecast_data = response.json()
    min_temp = forecast_data["DailyForecasts"][0]["Temperature"]["Minimum"]["Value"]
    max_temp = forecast_data["DailyForecasts"][0]["Temperature"]["Maximum"]["Value"]

    if unit_type == "C":
        min_temp = convert(min_temp)
        max_temp = convert(max_temp)

    avg = (max_temp + min_temp)/2

    emo = emojize(avg, unit_type)

    temp = f"{emo} {min_temp}°{unit_type}-{max_temp}°{unit_type}"

    return temp


def five_days_forecast(key, unit_type):

    url = f"http://dataservice.accuweather.com/forecasts/v1/daily/5day/{key}"
    params = {
        "apikey": "kcUZeS2FLjy7CFINT6qJyKiWJ6nlB7N3",
        "language": "en"
    }
    response = requests.get(url, params=params)
    forecast_data = response.json()
    daily_forecast = []

    for day in forecast_data["DailyForecasts"]:
        d = datetime.fromisoformat(day["Date"])
        weekday = d.strftime("%a")
        min_temp = day["Temperature"]["Minimum"]["Value"]
        max_temp = day["Temperature"]["Maximum"]["Value"]

        if unit_type == "C":
            min_temp = convert(min_temp)
            max_temp = convert(max_temp)

        avg = (max_temp + min_temp)/2

        emo = emojize(avg, unit_type)

        temp = f"{weekday}: {emo} {min_temp}°{unit_type}-{max_temp}°{unit_type}"

        daily_forecast.append(temp)

    return daily_forecast


def convert(temp):

    f = temp
    c = (f - 32) * 5/9

    return round(c, 1)

def emojize(avg, unit_type):

    if unit_type == "C":
        avg = avg * 9/5 + 32
    if avg <= 32:
        emo = "❄️"   # Freezing
    elif 33 <= avg <= 50:
        emo = "🧥"   # Cold
    elif 51 <= avg <= 68:
        emo = "🌤️"  # Mild / Cool
    elif 69 <= avg <= 85:
        emo = "☀️"   # Warm
    else:
        emo = "🔥"   # Hot

    return emo


if __name__ == "__main__":
    main()
