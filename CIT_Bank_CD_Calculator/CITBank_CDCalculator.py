from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementClickInterceptedException, TimeoutException
import time

# Setup driver
driver = webdriver.Chrome()
driver.maximize_window()

# Go to CIT Bank CD Calculator
driver.get("https://www.cit.com/cit-bank/resources/calculators/certificate-of-deposit-calculator")

wait = WebDriverWait(driver, 15)

try:
    # Wait for principal input and fill it
    principal_input = wait.until(EC.element_to_be_clickable((By.ID, "cdPrincipal")))
    principal_input.clear()
    principal_input.send_keys("10000")

    # Wait for term input and fill it
    term_input = wait.until(EC.element_to_be_clickable((By.ID, "cdTerm")))
    term_input.clear()
    term_input.send_keys("12")

    # Select compounding dropdown
    dropdown = wait.until(EC.element_to_be_clickable((By.ID, "mat-select-0")))

    # Scroll into view to avoid intercept
    driver.execute_script("arguments[0].scrollIntoView(true);", dropdown)

    try:
        dropdown.click()
    except ElementClickInterceptedException:
        # fallback to JS click if intercepted
        driver.execute_script("arguments[0].click();", dropdown)

    # Wait for the dropdown options to be visible and select "Monthly"
    monthly_option = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[text()='Monthly']")))
    monthly_option.click()

    # Wait a moment for calculation to update
    time.sleep(2)

    # Locate the output element and get the calculated interest or maturity value
    output_field = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "input[formcontrolname='cdMaturityValue']")))
    result = output_field.get_attribute("value")
    print("Calculated Maturity Value:", result)

except TimeoutException:
    print("Timed out waiting for an element. Please check your selectors or page load.")
finally:
    driver.quit()
