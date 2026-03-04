from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config.config import *
from utils.reporter_utility import *


def test_device_ui():
    service=Service(ChromeDriverManager().install())
    driver=webdriver.Chrome(service=service)
    wait=WebDriverWait(driver,10)
    try:
        report("STEP 1: Opening Login page")
        driver.get(BASE_URL)
        username = wait.until(EC.visibility_of_element_located((By.ID, "username")))
        password = driver.find_element(By.ID, "password")
        login_btn = driver.find_element(By.ID, "login")
        username.send_keys(USERNAME)
        password.send_keys(PASSWORD)
        login_btn.click()

        report("STEP 2: Login submitted")

        try:
            wait.until(EC.visibility_of_element_located((By.ID, "devicePage")))
            report("LOGIN SUCCESS", "PASS")
        except:
            report("LOGIN FAILED", "FAIL")
            return

        report("STEP 3: Searching device")

        search_box = wait.until(
            EC.visibility_of_element_located((By.ID, "deviceSearch"))
        )
        search_box.send_keys(DEVICE_ID)
        driver.find_element(By.ID, "searchBtn").click()
        status_element = wait.until(
            EC.visibility_of_element_located((By.ID, "deviceStatus"))
        )
        actual_status = status_element.text

        report(f"Device Status Found: {actual_status}")

        if actual_status == EXPECTED_STATUS:
            report("STATUS VALIDATION", "PASS")
        else:
            report(
                f"STATUS VALIDATION FAILED Expected:{EXPECTED_STATUS} Actual:{actual_status},{DEVICE_ID} is MISSING ",
                "FAIL",
            )

    except Exception as e:
        report(f"TEST ERROR: {str(e)}", "FAIL")

    finally:
        driver.quit()

    if __name__ == "__main__":
        test_device_ui()


