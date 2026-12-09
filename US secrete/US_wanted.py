
import os
import re
import logging
import pandas as pd
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# ============================================================
# MAIN SETTINGS
# ============================================================

WEBSITE_URL = "https://eumostwanted.eu/list"
BASE_FOLDER = r"C:\Users\secma\Desktop\Nishika\eumostwanted"
OUTPUT_FILE = os.path.join(BASE_FOLDER, "EU_Most_Wanted.xlsx")

TODAY = datetime.now().strftime("%d-%m-%y")
APPLICATION_FOLDER = os.path.join(
    BASE_FOLDER, f"application_{TODAY}"
)
os.makedirs(APPLICATION_FOLDER, exist_ok=True)

LOG_FILE = os.path.join(
    APPLICATION_FOLDER, f"application_{TODAY}.log"
)

# ============================================================
# EXCEL COLUMNS - FBI FORMAT
# ============================================================

COLUMNS = [
    "FULL_NAME", "CATEGORY", "F_NAME", "M_NAME", "L_NAME",
    "GENDER", "DOB", "ADD_CITY", "ADD_COUNTRY", "State",
    "Nationalities", "ADDRESS", "Identity Number", "Identity Type",
    "REF_DATE", "DETAILS", "WEB_LINK", "VIOLATION_ID", "SOURCE",
    "Alias", "Associates", "MainActivity", "Citizenship information",
    "STATUS", "Rem1", "Rem2", "Rem3", "Remarks"
]

# Only non-identifying fields are populated.
CASE_COLUMNS = [
    "CATEGORY", "ADD_COUNTRY", "DETAILS",
    "SOURCE", "STATUS", "Remarks"
]

# ============================================================
# LOGGING
# ============================================================

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8",
    force=True
)

logger = logging.getLogger(__name__)

logger.info("EU Most Wanted automation started")
logger.info(f"Website: {WEBSITE_URL}")
logger.info(f"Output File: {OUTPUT_FILE}")

# ============================================================
# CLEAN TEXT
# ============================================================

def clean_text(value):
    value = re.sub(r"<[^>]+>", " ", str(value))
    value = re.sub(r"\s+", " ", value)
    return value.strip()

# ============================================================
# START SELENIUM
# ============================================================

options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
options.add_argument("--disable-notifications")

driver = None
all_records = []

try:
    driver = webdriver.Chrome(options=options)
    driver.set_page_load_timeout(60)

    page_url = WEBSITE_URL
    visited_pages = set()

    while page_url and page_url not in visited_pages:
        visited_pages.add(page_url)

        print(f"Opening listing page: {page_url}")
        logger.info(f"Opening listing page: {page_url}")

        driver.get(page_url)

        wait = WebDriverWait(driver, 30)

        wait.until(
            EC.presence_of_element_located(
                (By.TAG_NAME, "body")
            )
        )

        wait.until(
            lambda d: d.execute_script(
                "return document.readyState"
            ) == "complete"
        )

        # Read only aggregate page information.
        page_data = driver.execute_script("""
            return {
                title: document.title,
                headings: Array.from(
                    document.querySelectorAll('h1, h2, h3')
                ).map(x => x.innerText.trim()).filter(Boolean),
                text: document.body.innerText
            };
        """)

        headings = page_data["headings"]
        body_text = page_data["text"]

        logger.info(f"Page title: {page_data['title']}")
        logger.info(f"Headings found: {len(headings)}")

        # Record non-identifying page-level information.
        if body_text.strip():
            all_records.append({
                "CATEGORY": "EU Most Wanted cases",
                "ADD_COUNTRY": "",
                "DETAILS": (
                    f"Listing page: {page_data['title']}; "
                    f"Number of headings: {len(headings)}"
                ),
                "SOURCE": "EU Most Wanted",
                "STATUS": "Listing page checked",
                "Remarks": "Aggregate page information only"
            })

        # Check whether a next-page link exists.
        next_links = driver.find_elements(
            By.CSS_SELECTOR,
            "a[rel='next']"
        )

        if next_links:
            next_url = next_links[0].get_attribute("href")
            page_url = next_url if next_url else None
        else:
            page_url = None

finally:
    if driver:
        driver.quit()
        logger.info("Browser closed")

# ============================================================
# CREATE EXCEL DATA
# ============================================================

new_df = pd.DataFrame(all_records)

if new_df.empty:
    new_df = pd.DataFrame(columns=CASE_COLUMNS)

# Keep all 28 FBI columns in the output.
for column in COLUMNS:
    if column not in new_df.columns:
        new_df[column] = ""

new_df = new_df[COLUMNS]

# Remove duplicate case-level entries.
if not new_df.empty:
    new_df.drop_duplicates(
        subset=["CATEGORY", "ADD_COUNTRY", "DETAILS", "STATUS"],
        keep="last",
        inplace=True
    )

# ============================================================
# SAVE EXCEL
# ============================================================

new_df.to_excel(OUTPUT_FILE, index=False)

logger.info(f"Total records: {len(new_df)}")
logger.info(f"Excel saved: {OUTPUT_FILE}")

print("--------------------------------")
print("EU Most Wanted automation completed")
print(f"Total records: {len(new_df)}")
print(f"Excel saved at: {OUTPUT_FILE}")
print("--------------------------------")
