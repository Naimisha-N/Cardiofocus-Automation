import requests
from config.config import API_BASE, API_TOKEN, DEVICE_ID, EXPECTED_STATUS
from utils.reporter_utility import report

def test_device_api():

    url = f"{API_BASE}/api/devices/{DEVICE_ID}"
    headers = {
        "Authorization": f"Bearer {API_TOKEN}",
        "Content-Type": "application/json"
    }

    try:
        report("STEP 1: Calling Device API")

        response = requests.get(url, headers=headers)
        if response.status_code != 200:
            report(f"API ERROR Status Code:{response.status_code}", "FAIL")
            return

        report("API CALL SUCCESS", "PASS")

        data = response.json()
        device_status = data.get("status")

        report(f"Device Status from API: {device_status}")

        if device_status == EXPECTED_STATUS:
            report("API STATUS VALIDATION", "PASS")
        else:
            report("API STATUS VALIDATION FAILED", "FAIL")

    except requests.exceptions.RequestException as e:
        report(f"API REQUEST ERROR: {str(e)}", "FAIL")


if __name__ == "__main__":
    test_device_api()
