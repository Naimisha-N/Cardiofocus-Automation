#CardioFocus Automation Assignment
This repository contains UI and API automation scripts for validating device status in the cardiofocus Device Portal.

CardioFocus Automation Assignment:
This project demonstrates automation for validating the CardioFocus Device Portal using both UI and API automation.
The tests written verify that the device status displayed in the UI matches expected values and API responses.

Environment Setup:
Python Version-Python 3.9+

Install Dependencies: 
    pip install -r requirements.txt
Install ChromeDriver-Download ChromeDriver compatible with your Chrome version and add it to PATH.

Running Tests:
Run UI Automation-
    python ui_test/device_ui_test.py
Run API Automation-
    python api_test/device_api_test.py
Run Combined Validation-
    python combined_test/ui_api_test.py

Reporting:
All results are printed to: console
and saved to: test_report.txt

Each validation step outputs:
    PASS
    FAIL
    INFO

Design Approach:

1.Modular Structure

The framework separates:
        UI automation
        API automation
        Configuration
        Reporting utilities
This improves maintainability and scalability.

2.Error Handling

The scripts include handling for:
    Login failures
    Missing devices
    API request failures
    Invalid responses

3.Security Best Practices

Sensitive values such as credentials and tokens are stored in: config.py
These could also be replaced with environment variables in production systems.

Assumptions-
Portal uses element IDs such as:
    username
    password
    login
    deviceSearch
    deviceStatus
API returns JSON format:

    {
       "device_id": "D-101",
       "status": "ACTIVE"
    }

Future Improvements-
    Page Object Model implementation
    CI/CD integration (GitHub Actions or Jenkins)
    HTML reporting
    Parallel test execution
    Email notifications for test results
