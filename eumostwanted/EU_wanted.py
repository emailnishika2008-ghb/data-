
import os
import re
import logging
import pandas as pd
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

# ==================== SETTINGS ====================

BASE_FOLDER = r"C:\Users\secma\Desktop\Nishika\eumostwanted"
PROFILE_URL = "https://eumostwanted.eu/#/osei-ntiamoah-stephen"
OUTPUT_FILE = os.path.join(BASE_FOLDER, "EU_Most_Wanted.xlsx")

TODAY = datetime.now().strftime("%d-%m-%y")
APPLICATION_FOLDER = os.path.join(BASE_FOLDER, f"application_{TODAY}")
LOG_FILE = os.path.join(APPLICATION_FOLDER, f"application_{TODAY}.log")

os.makedirs(APPLICATION_FOLDER, exist_ok=True)

# ==================== LOGGING ====================

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    encoding="utf-8",
    force=True
)

logger = logging.getLogger(__name__)

# ==================== EXCEL COLUMNS ====================

COLUMNS = [
    "FULL_NAME", "CATEGORY", "F_NAME", "M_NAME", "L_NAME",
    "GENDER", "DOB", "ADD_CITY", "ADD_COUNTRY", "State",
    "Nationalities", "ADDRESS", "Identity Number",
    "Identity Type", "REF_DATE", "DETAILS", "WEB_LINK",
    "VIOLATION_ID", "SOURCE", "Alias", "Associates",
    "Main Activity", "Citizenship information", "STATUS",
    "Rem1", "Rem2", "Rem3", "Remarks"
]

# ==================== FIELD EXTRACTION ====================

def get_field(lines, label):
    for index, line in enumerate(lines):
        if label.lower() in line.lower():
            value = re.sub(
                rf"^{re.escape(label)}\s*:?\s*",
                "",
                line,
                flags=re.IGNORECASE
            ).strip()

            if value:
                return value

            if index + 1 < len(lines):
                return lines[index + 1].strip()

    return ""

# ==================== MAIN PROGRAM ====================

driver = None

try:
    logger.info("EU Most Wanted automation started")
    logger.info(f"Profile URL: {PROFILE_URL}")

    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)
    driver.get(PROFILE_URL)

    WebDriverWait(driver, 30).until(
        lambda d: d.find_element(By.TAG_NAME, "body")
    )

    logger.info("Website opened successfully")

    page_text = driver.find_element(By.TAG_NAME, "body").text
    lines = [line.strip() for line in page_text.splitlines() if line.strip()]

    # Extract only non-identifying case information
    crime = get_field(lines, "CRIME")
    wanted_by = ""

    for line in lines:
        match = re.search(r"Wanted by\s+(.+)", line, re.IGNORECASE)
        if match:
            wanted_by = match.group(1).strip()
            break

    case_status = get_field(lines, "STATE OF CASE")

    published = ""
    last_modified = ""

    for line in lines:
        if "PUBLISHED:" in line.upper():
            date_text = line.split(":", 1)[-1].strip()

            published_match = re.search(
                r"on\s+(.+?)(?:,\s*last modified|$)",
                date_text,
                re.IGNORECASE
            )

            modified_match = re.search(
                r"last modified on\s+(.+)",
                date_text,
                re.IGNORECASE
            )

            if published_match:
                published = published_match.group(1).strip()

            if modified_match:
                last_modified = modified_match.group(1).strip()

    details = (
        f"Crime: {crime}; "
        f"State of case: {case_status}"
    )

    # Same 28-column format as FBI
    row = {column: "" for column in COLUMNS}

    row["CATEGORY"] = crime
    row["ADD_COUNTRY"] = wanted_by
    row["REF_DATE"] = published
    row["DETAILS"] = details
    row["WEB_LINK"] = "https://eumostwanted.eu/"
    row["SOURCE"] = "EU Most Wanted"
    row["STATUS"] = case_status
    row["Remarks"] = f"Last modified: {last_modified}"

    # Create Excel file
    df = pd.DataFrame([row], columns=COLUMNS)
    df.to_excel(OUTPUT_FILE, index=False)

    logger.info(f"Crime: {crime}")
    logger.info(f"Wanted by: {wanted_by}")
    logger.info(f"Case status: {case_status}")
    logger.info(f"Published date: {published}")
    logger.info(f"Last modified: {last_modified}")
    logger.info(f"Excel file created: {OUTPUT_FILE}")

    print("EU Most Wanted data extracted successfully")
    print(f"Output: {OUTPUT_FILE}")

except Exception as e:
    logger.exception(f"Error occurred: {e}")
    print(f"Error: {e}")

finally:
    if driver:
        driver.quit()
        logger.info("Browser closed")

    logger.info("EU Most Wanted automation finished")
