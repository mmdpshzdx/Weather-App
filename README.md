# Weather App

#### Video Demo: <https://youtu.be/EWfk5UwVabo>

#### Description
The Weather App is a Python command-line tool that fetches weather forecasts from AccuWeather for a user-specified location. Users can view either **today's forecast** or a **five-day forecast**. The program displays minimum and maximum temperatures and allows users to choose whether to see temperatures in **Fahrenheit or Celsius**. Each day in the five-day forecast also shows the **weekday** for easier readability. Additionally, the program displays an **emoji representing the average temperature**, making the forecast visually engaging.

#### Project Overview
The project is structured around a single Python script. It demonstrates practical usage of **APIs**, **JSON data handling**, **date manipulation**, **input validation**, **basic unit conversion**, and **data visualization with emojis** in Python.

#### File Structure
- `weather.py`: The main script containing all code logic.
  - `main()`: Handles user input for location, forecast type, and unit selection, validates city input, and coordinates output.
  - `location_key(location)`: Retrieves the AccuWeather location key for the specified city.
  - `one_day_forecast(key, unit_type)`: Fetches and formats today’s forecast, converting temperatures to the chosen unit, and shows an emoji based on the average temperature.
  - `five_days_forecast(key, unit_type)`: Fetches the 5-day forecast, converts ISO 8601 date strings into weekdays, formats each day with min/max temperatures in the chosen unit, and shows an emoji for each day.
  - `convert(temp)`: Converts temperatures from Fahrenheit to Celsius when needed.
  - `emojize(avg, unit_type)`: Maps the average temperature to a corresponding emoji:
    - ❄️ Freezing
    - 🧥 Cold
    - 🌤️ Mild / Cool
    - ☀️ Warm
    - 🔥 Hot

#### Design Choices
- **City Input Validation:** Ensures users enter a valid city name containing only letters, avoiding API errors or invalid queries.
- **Temperature Unit Selection:** Users can choose F or C, making the program more flexible internationally.
- **Emoji Indicators:** Average temperatures are represented by emojis for quick visual understanding of the forecast.
- **Command-line Interface:** Simple, interactive, and cross-platform.
- **Functions for Separation of Concerns:** Each core task is in its own function for readability and maintainability.
- **Use of `datetime` for Formatting:** Converts API ISO 8601 date strings into readable weekdays.
- **Flexible Forecast Options:** Users can choose between a single-day or five-day forecast.

#### Usage
1. Run the script:
    ```bash
    python weather.py
    ```
2. Enter a location when prompted (letters only).
3. Select forecast type: `1` for today or `5` for five days.
4. Choose temperature unit: `F` for Fahrenheit or `C` for Celsius.
5. The forecast is displayed in the console with min/max temperatures, weekday (for 5-day forecasts), and an emoji representing the average temperature.

#### Dependencies
- `requests` for API requests.
- `datetime` for date parsing and formatting.

#### If you get an error while running the code, it means the API key has expired. To fix this, go to <https://developer.accuweather.com/> and get a new key. Replace the `apikey` in the code with a new key. 
