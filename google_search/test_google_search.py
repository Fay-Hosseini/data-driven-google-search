import pytest
from openpyxl import load_workbook
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Load Excel data once
excel_path = "test_data_0.xlsx"
workbook = load_workbook(filename="test_data_0.xlsx")
sheet = workbook.active

# Read Excel rows, skip header
test_data = []
for row in sheet.iter_rows(min_row=2, values_only=True):
    search_query, expected_title = row
    test_data.append((search_query, expected_title))


@pytest.mark.parametrize("query,expected", test_data)
def test_google_search(driver, query, expected):
    driver.get("https://www.google.com")

    search_box = driver.find_element("name", "q")
    search_box.clear()
    search_box.send_keys(query)
    search_box.submit()

    # Wait until the page title contains the expected word
    WebDriverWait(driver, 10).until(EC.title_contains(expected))

    # Assert expected text is in the page title
    assert expected in driver.title
