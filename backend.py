from dotenv import load_dotenv
import requests
import os

load_dotenv()
api_key = os.getenv('API_KEY')
url = os.getenv("URL").replace('{API key}', api_key)


def get_data(place, forecast_days):
    final_url = url.replace("{city name}", place)

    response = requests.get(final_url)
    data = response.json()

    nr_values = 8 * forecast_days
    filtered = data['list'][:nr_values]

    return filtered


if __name__ == "__main__":
    print("Temperatures:")
    print(get_data(place="Budapest", forecast_days=3))
    print("Sky:")
    print(get_data(place="Budapest", forecast_days=3, kind="Sky"))
