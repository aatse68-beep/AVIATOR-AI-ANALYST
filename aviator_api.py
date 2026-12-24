
import os
import requests

BASE_URL = "https://api.aiaviator.com.br/api/v1"

API_KEY = os.getenv("AVIATOR_API_KEY")

def api_get(endpoint):
    if not API_KEY:
        return {"ok": False, "message": "Clé API manquante"}

    headers = {
        "X-Api-Key": API_KEY
    }

    try:
        response = requests.get(
            f"{BASE_URL}/{endpoint}",
            headers=headers,
            timeout=20
        )
        response.raise_for_status()
        return response.json()

    except requests.RequestException as error:
        return {
            "ok": False,
            "message": str(error)
        }

def test_api():
    print("TEST CONNEXION AVIATOR API")

    for endpoint in ["games", "usage"]:
        print(f"\n--- {endpoint.upper()} ---")
        result = api_get(endpoint)
        print(result)

if __name__ == "__main__":
    test_api()
