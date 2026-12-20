import requests
import time

BASE_URL = "http://10.3.10.104:3000"


def get_token(session):
    response = session.post(
        f"{BASE_URL}/api/token",
        timeout=5
    )

    response.raise_for_status()

    data = response.json()

    return data["token"]


def verify_token(session, token):
    headers = {
        "Authorization": f"Bearer {token}"
    }

    response = session.post(
        f"{BASE_URL}/api/verify",
        headers=headers,
        timeout=5
    )

    response.raise_for_status()

    data = response.json()

    return data["secret"]


def get_flag(session, token, secret):
    headers = {
        "Authorization": f"Bearer {token}"
    }

    payload = {
        "secret": secret
    }

    response = session.post(
        f"{BASE_URL}/api/flag",
        headers=headers,
        json=payload,
        timeout=5
    )

    response.raise_for_status()

    data = response.json()

    return data["flag"]


def main():
    try:
        start = time.perf_counter()

        with requests.Session() as session:

            token = get_token(session)

            secret = verify_token(session, token)

            flag = get_flag(session, token, secret)

        elapsed = time.perf_counter() - start

        print("Token received successfully")
        print("Token verified successfully")
        print("Flag:", flag)
        print(f"Time taken: {elapsed:.3f} seconds")

    except requests.RequestException as error:
        print("API error:", error)

    except (KeyError, ValueError) as error:
        print("Invalid API response:", error)


if __name__ == "__main__":
    main()
