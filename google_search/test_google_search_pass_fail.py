import pytest
from openpyxl import load_workbook
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

# -------------------------------
# Load Excel test data
# -------------------------------
workbook = load_workbook("test_data.xlsx")
sheet = workbook.active

# Add header for result column if it doesn't exist
if sheet.cell(row=1, column=3).value is None:
    sheet.cell(row=1, column=3).value = "Result"
    workbook.save("test_data.xlsx")

# Clear previous results in the Result column
for row in sheet.iter_rows(min_row=2, max_col=3, min_col=3):
    for cell in row:
        cell.value = None

workbook.save("test_data.xlsx")

# Read rows, skip header, store row number
test_data = []
for i, row in enumerate(sheet.iter_rows(min_row=2, values_only=True), start=2):
    search_query = row[0]
    expected_title = row[1] # Only the search query column
    test_data.append((i, search_query, expected_title))


# -------------------------------
# Test definition
# -------------------------------
@pytest.mark.parametrize("row_number, query, expected", test_data)
def test_google_search(driver, row_number, query, expected):
    driver.get("https://www.google.com")

    search_box = driver.find_element("name", "q")
    search_box.clear()
    search_box.send_keys(query)
    search_box.submit()

    # Try to assert and write result to Excel
    try:
         # Wait until the page title contains the expected word
        WebDriverWait(driver, 10).until(EC.title_contains(expected))
        assert expected in driver.title
        sheet.cell(row=row_number, column=3).value = "PASS"  # Column 3 for result
    except AssertionError:
        sheet.cell(row=row_number, column=3).value = "FAIL"
        raise  # Keep pytest aware of failure

    # Save the Excel file after each test
    workbook.save("test_data.xlsx")