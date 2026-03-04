from api_test.device_api_test import test_device_api
from ui_test.device_ui_test import test_device_ui
from utils.reporter_utility import report

def combined_validation():

    report("STARTING API VALIDATION")
    test_device_api()

    report("STARTING UI VALIDATION")
    test_device_ui()

if __name__ == "__main__":
    combined_validation()