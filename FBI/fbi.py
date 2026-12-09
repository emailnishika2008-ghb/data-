import os
import re
import json
import time
import logging
import pandas as pd
from html import unescape
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

# ==================== MAIN SETTINGS ====================

API_URL = "https://api.fbi.gov/wanted/v1/list"
BASE_FOLDER = r"C:\Users\secma\Desktop\Nishika\FBI"
OUTPUT_FILE = os.path.join(BASE_FOLDER, "FBI_Wanted.xlsx")
TODAY = datetime.now().strftime("%d-%m-%y")
APPLICATION_FOLDER = os.path.join(BASE_FOLDER, "application_" + TODAY)
LOG_FILE = os.path.join(APPLICATION_FOLDER, "application_" + TODAY + ".log")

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
logger.info("FBI automation started")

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

# ==================== CLEAN API VALUES ====================

def get_value(value):
    if isinstance(value, list):
        value = "; ".join(str(item) for item in value if item)
    if value is None:
        return ""
    value = unescape(str(value))
    value = re.sub(r"<[^>]+>", " ", value)
    value = re.sub(r"\s+", " ", value)
    return value.strip()

# ==================== STEP 1: COLLECT FBI RECORDS ====================

def get_fbi_records(driver):
    all_records = []
    page = 1
    total_records = 0

    while True:
        page_url = f"{API_URL}?page={page}"
        logger.info(f"Reading Page: {page}")
        print(f"Reading Page: {page}")

        driver.get(page_url)

        page_text = WebDriverWait(driver, 30).until(
            lambda browser: browser.find_element(By.TAG_NAME, "body").text.strip()
        )

        data = json.loads(page_text)
        records = data.get("items", [])

        if not records:
            break

        all_records.extend(records)
        total_records = data.get("total", total_records)

        logger.info(f"Page {page}: {len(records)} records received")
        print(f"Total Records Collected: {len(all_records)}")

        if total_records and len(all_records) >= total_records:
            break

        page += 1
        time.sleep(1)

    logger.info(f"Total Records Collected: {len(all_records)}")
    return all_records

# ==================== STEP 2: PREPARE EXCEL DATA ====================

def prepare_data(person):
    full_name = get_value(person.get("title"))
    nationality = get_value(person.get("nationality"))
    dob_values = person.get("dates_of_birth_used") or []
    formatted_dobs = []

    for dob in dob_values:
        try:
            date_value = datetime.strptime(dob, "%B %d, %Y")
            formatted_dobs.append(date_value.strftime("%d/%m/%Y"))
        except (ValueError, TypeError):
            formatted_dobs.append(get_value(dob))

    dob = formatted_dobs[0] if formatted_dobs else ""
    details = []

    if len(formatted_dobs) > 1:
        details.append("Other DOB(s) - " + "; ".join(formatted_dobs[1:]))

    detail_fields = [
        "additional_information", "physical_description", "race",
        "hair", "eyes", "height", "weight", "scars_and_marks",
        "locations", "field_offices"
    ]

    for field in detail_fields:
        value = get_value(person.get(field))
        if value:
            details.append(f"{field.replace('_', ' ').title()} - {value}")

    return {
        "FULL_NAME": full_name,
        "CATEGORY": "P",
        "F_NAME": "",
        "M_NAME": "",
        "L_NAME": "",
        "GENDER": get_value(person.get("sex")),
        "DOB": dob,
        "ADD_CITY": "",
        "ADD_COUNTRY": nationality,
        "State": "",
        "Nationalities": nationality,
        "ADDRESS": get_value(person.get("locations")),
        "Identity Number": get_value(person.get("ncic")),
        "Identity Type": "NCIC" if person.get("ncic") else "",
        "REF_DATE": get_value(person.get("publication")),
        "DETAILS": "; ".join(details),
        "WEB_LINK": get_value(person.get("url")),
        "VIOLATION_ID": get_value(person.get("uid")),
        "SOURCE": "FBI",
        "Alias": get_value(person.get("aliases")),
        "Associates": get_value(person.get("associates")),
        "Main Activity": get_value(person.get("description")),
        "Citizenship information": get_value(person.get("place_of_birth")),
        "STATUS": get_value(person.get("status")),
        "Rem1": get_value(person.get("warning_message")),
        "Rem2": get_value(person.get("caution")),
        "Rem3": get_value(person.get("reward_text")),
        "Remarks": get_value(person.get("remarks"))
    }

# ==================== STEP 3: SAVE EXCEL ====================

def save_excel(records):
    if os.path.exists(OUTPUT_FILE):
        old_data = pd.read_excel(OUTPUT_FILE)
        for column in COLUMNS:
            if column not in old_data.columns:
                old_data[column] = ""
        old_data = old_data[COLUMNS]
    else:
        old_data = pd.DataFrame(columns=COLUMNS)

    existing_links = set(old_data["WEB_LINK"].fillna("").astype(str))
    new_rows = []

    for person in records:
        row = prepare_data(person)
        link = row["WEB_LINK"]

        if link and link in existing_links:
            continue

        new_rows.append(row)
        if link:
            existing_links.add(link)

    new_data = pd.DataFrame(new_rows, columns=COLUMNS)
    final_data = pd.concat([old_data, new_data], ignore_index=True)
    final_data.to_excel(OUTPUT_FILE, index=False)

    logger.info(f"New Records Added: {len(new_rows)}")
    logger.info(f"Total Excel Records: {len(final_data)}")
    print(f"New Records Added: {len(new_rows)}")
    print(f"Total Records: {len(final_data)}")
    print(f"Excel Saved: {OUTPUT_FILE}")

# ==================== MAIN PROGRAM ====================

driver = None

try:
    logger.info("Opening Chrome")
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)

    records = get_fbi_records(driver)
    save_excel(records)

    logger.info("FBI automation completed successfully")
    print("FBI Automation Completed")

except Exception as error:
    logger.exception(f"Error: {error}")
    print(f"Error: {error}")

finally:
    if driver:
        driver.quit()
    logger.info("Browser closed")
