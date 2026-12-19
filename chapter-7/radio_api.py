import requests


def get_channels():
    url = "https://api.sr.se/api/v2/channels"

    params = {
        "format": "json",
        "pagination": "false"
    }

    try:
        response = requests.get(url, params=params, timeout=10)

        response.raise_for_status()

        data = response.json()

        return data["channels"]

    except requests.RequestException as error:
        print("API error:", error)
        return []

    except (ValueError, KeyError):
        print("Invalid API response")
        return []
