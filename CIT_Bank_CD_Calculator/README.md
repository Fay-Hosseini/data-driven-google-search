Here’s a smooth, beginner-friendly **practice example** for **data-driven testing** using **Python**, **Selenium**, and **openpyxl**, based on the CIT Bank Certificate of Deposit calculator linked earlier.

---

### Scenario Overview

We’ll create a simple Excel file with test inputs—amount, term (months), interest rate—and expected results (e.g., the final value calculated by the site). Then our script will:

1. Read the test data from Excel using **openpyxl**
2. Open the CIT Bank CD calculator in a browser with **Selenium**
3. Enter each set of data into the form fields
4. Retrieve the calculator’s output
5. Compare it to the expected value in Excel
6. Write “Pass” or “Fail” back into the Excel sheet

This mirrors what's done in existing Java-based frameworks for this calculator ([GitHub][1])—but we’ll do it in Python so it’s more accessible to beginners.

---

### 1. Example Excel File Structure

Call this file `cd_testdata.xlsx`, with a single sheet named `Sheet1`.

| Amount | Term (months) | Interest Rate (%) | Expected Final Value | Result |
| ------ | ------------- | ----------------- | -------------------- | ------ |
| 1000   | 12            | 1.5               | 1015                 |        |
| 5000   | 24            | 2.0               | 5200                 |        |

*Note: You can calculate and fill in "Expected Final Value" manually or via another tool.*

---

### 2. Python Script Example

```python
import openpyxl
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

# --- Setup ---
wb = openpyxl.load_workbook("cd_testdata.xlsx")
sheet = wb["Sheet1"]

driver = webdriver.Chrome()  # or whichever browser driver
driver.get("https://www.cit.com/cit-bank/resources/calculators/certificate-of-deposit-calculator/")


AMOUNT_INPUT = (By.ID, "mat-input-0")
TERM_INPUT = (By.ID, "mat-input-1")
RATE_INPUT = (By.ID, "mat-input-2")
COMPOUND_DROPDOWN = (By.ID, "mat-select-0")
OUTPUT_FIELD = (By.XPATH, "//button[@id='CIT-chart-submit']")

# --- Loop through each row of test data ---
for row in range(2, sheet.max_row + 1):
    amount = sheet.cell(row,1).value
    term = sheet.cell(row,2).value
    rate = sheet.cell(row,3).value
    expected = sheet.cell(row,4).value

    # Fill form
    driver.find_element(*AMOUNT_INPUT).clear()
    driver.find_element(*AMOUNT_INPUT).send_keys(str(amount))

    driver.find_element(*TERM_INPUT).clear()
    driver.find_element(*TERM_INPUT).send_keys(str(term))

    driver.find_element(*RATE_INPUT).clear()
    driver.find_element(*RATE_INPUT).send_keys(str(rate))

    
    driver.find_element(*OUTPUT_FIELD).click()
    time.sleep(2)  # wait for calculation

    actual_value = driver.find_element(*OUTPUT_FIELD).text
    try:
        actual = float(actual_value.replace(',', '').strip())
    except:
        actual = None

    result = "Pass" if actual == expected else "Fail"
    sheet.cell(row, 5).value = result

# Save results and close
wb.save("cd_testdata_results.xlsx")
driver.quit()
```

---

### 3. Why This Is a Great Starter Example

* **Hands-on** – You get to work with Excel, Selenium, and real web interaction.
* **Test automation** – You’re not just learning syntax; you're automating a real tool.
* **Immediate feedback** – The “Result” column shows which test cases passed or failed at a glance.

---

### 4. What You’ll Need to Do

* **Inspect the CIT page** using your browser’s Developer Tools to confirm:

  * The **IDs or locators** of the input fields and calculate button
  * How the **result** is displayed and accessed
* **Update the script locators** (`AMOUNT_INPUT`, etc.) based on what you find
* **Fill the “Expected Final Value”** in your Excel sheet accurately
* Run the script and **review the results**

---

### Final Thoughts

This practice example brings together two key automation concepts:

1. **Data-driven testing** — your script dynamically reads inputs and expected outputs from Excel
2. **Web interaction with Selenium** — your script interacts with a real calculator form

Once you're comfortable, you can add more complexity: error handling, floating-point tolerances (e.g. allow a small margin of error), logging, or even screenshots on failures.

Want help refining locators or polishing the script? Just let me know—I’m happy to help you level it up!

[1]: https://github.com/SeenivasanIyappan/CIT-Bank-CD-Calculator-Automation?utm_source=chatgpt.com "SeenivasanIyappan/CIT-Bank-CD-Calculator-Automation - GitHub"
