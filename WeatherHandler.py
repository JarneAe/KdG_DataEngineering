import json
from datetime import datetime, timedelta

key_dict = {
    'unpleasant': 1,
    'neutral': 2,
    'pleasant': 3,
    'unknown': 4
}


def get_weather_category(data):
    temp_celsius = data.get('main', {}).get('temp', 0) - 273.15

    weather_conditions = {
        'Rain': 'unpleasant',
        'Snow': 'unpleasant',
        'Clear': 'pleasant' if temp_celsius > 15 else 'neutral'
    }

    weather_condition = data.get('weather', [{}])[0].get('main', '')

    return weather_conditions.get(weather_condition, 'neutral')


def get_local_time(data):
    timezone_offset = data.get('timezone', 0)
    utc_time = datetime.utcnow()
    local_time = utc_time + timedelta(seconds=timezone_offset)
    return local_time.strftime('%H:%M:%S')


def read_weather_data(file_path):
    try:
        with open(file_path) as f:
            data = json.load(f)
        weather_category = get_weather_category(data)
        local_time = get_local_time(data)
        return local_time, weather_category
    except (FileNotFoundError, json.JSONDecodeError):
        print(f"Error: Unable to open or parse file {file_path}")
        return None, 'unknown'


local_time, weather_category = read_weather_data('weatherInput/weather2600_1.json')
if local_time is not None:
    print(f"Weather at {local_time} was {weather_category}")
    print(f"The key value for {weather_category} is {key_dict[weather_category]}")
