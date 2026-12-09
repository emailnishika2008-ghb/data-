
import os
import re
import logging
import pandas as pd
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

# ==================== SETTINGS ====================

BASE_FOLDER = r"C:\Users\secma\Desktop\Nishika\World Bank Debarred Firms and Individuals"

WEBSITE_URL = "https://www.worldbank.org/en/projects-operations/procurement/debarred-firms"

TODAY = datetime.now().strftime("%d-%m-%y")

APPLICATION_FOLDER = os.path.join(BASE_FOLDER, f"application_{TODAY}")
LOG_FILE = os.path.join(APPLICATION_FOLDER, f"application_{TODAY}.log")

OUTPUT_FILE = os.path.join(BASE_FOLDER, "World_Bank_Debarred.xlsx")

COLUMNS = [
    "FULL_NAME", "CATEGORY", "F_NAME", "M_NAME", "L_NAME",
    "ADDITIONAL_INFO", "ADDRESS", "ADD_CITY", "ADD_COUNTRY",
    "Nationalities", "FROM_DATE", "TO_DATE", "STATUS",
    "DETAILS", "GROUNDS", "SOURCE", "WEB_LINK", "REF_DATE",
    "Rem1", "Rem2", "Rem3", "Remarks"
]

# Recognize clear legal-entity names only
FIRM_PATTERN = re.compile(
    r"\b(LIMITED|LTD|LLC|LLP|INC|INCORPORATED|"
    r"CORPORATION|CORP|PLC|GMBH|PVT|PTY|"
    r"PRIVATE LIMITED|PUBLIC LIMITED|"
    r"S\.A\.|S\.R\.L\.)\.?\s*$",
    re.IGNORECASE
)

# ==================== FOLDER AND LOGGING ====================

os.makedirs(APPLICATION_FOLDER, exist_ok=True)

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    force=True
)

logger = logging.getLogger()

# ==================== MAIN PROGRAM ====================

driver = None

try:

    print("Starting World Bank automation...")
    logger.info("World Bank automation started")

    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-extensions")

    driver = webdriver.Chrome(options=options)
    driver.set_script_timeout(300)

    print("Opening World Bank website...")
    logger.info("Opening World Bank website")

    driver.get(WEBSITE_URL)

    wait = WebDriverWait(driver, 60)

    # Wait until Kendo Grid is loaded with records
    wait.until(
        lambda d: d.execute_script("""
            var grid = window.jQuery &&
                window.jQuery("#k-debarred-firms").data("kendoGrid");

            return grid && grid.dataSource.total() > 0;
        """)
    )

    print("World Bank Kendo Grid found")
    logger.info("World Bank Kendo Grid found")

    print("Reading grid columns and records...")
    logger.info("Reading grid columns and records")

    # ==================== EXTRACT GRID DATA ====================

    result = driver.execute_async_script("""
        const callback = arguments[arguments.length - 1];

        try {

            const grid = window.jQuery("#k-debarred-firms").data("kendoGrid");

            if (!grid) {
                callback({error: "Kendo Grid not found"});
                return;
            }

            const ds = grid.dataSource;
            const total = ds.total();
            const pageSize = ds.pageSize() || 100;
            const totalPages = Math.ceil(total / pageSize);

            const columns = [];

            function getColumns(items) {

                items.forEach(function(col) {

                    if (col.columns && col.columns.length > 0) {
                        getColumns(col.columns);
                    }
                    else if (col.field) {

                        columns.push({
                            title: (col.title || "").trim().toLowerCase(),
                            field: col.field
                        });
                    }
                });
            }

            getColumns(grid.columns);

            const fieldMap = {};

            columns.forEach(function(col) {
                fieldMap[col.title] = col.field;
            });

            const nameField = fieldMap["firm name"];
            const infoField = fieldMap["additional firm info"];
            const addressField = fieldMap["address"];
            const countryField = fieldMap["country"];
            const fromField = fieldMap["from date"];
            const toField = fieldMap["to date"];
            const groundsField = fieldMap["grounds"];

            if (
                !nameField ||
                !infoField ||
                !addressField ||
                !countryField ||
                !fromField ||
                !toField ||
                !groundsField
            ) {

                callback({
                    error: "Required columns not found",
                    detectedColumns: columns.map(c => c.title)
                });

                return;
            }

            const allRows = [];

            // Only retain clearly identifiable company/legal-entity names
            const firmPattern = /\\b(LIMITED|LTD|LLC|LLP|INC|INCORPORATED|CORPORATION|CORP|PLC|GMBH|PVT|PTY|PRIVATE LIMITED|PUBLIC LIMITED|S\\.A\\.|S\\.R\\.L\\.)\\.?\\s*$/i;

            function readPage(page) {

                return ds.query({
                    page: page,
                    pageSize: pageSize
                }).then(function() {

                    ds.view().forEach(function(item) {

                        function getValue(field) {

                            let value = item.get
                                ? item.get(field)
                                : item[field];

                            if (value === null || value === undefined) {
                                return "";
                            }

                            return String(value).trim();
                        }

                        const fullName = getValue(nameField);

                        // Skip records that cannot be identified as firms
                        if (!firmPattern.test(fullName)) {
                            return;
                        }

                        allRows.push({

                            full_name: fullName,
                            additional_info: getValue(infoField),
                            address: getValue(addressField),
                            country: getValue(countryField),
                            from_date: getValue(fromField),
                            to_date: getValue(toField),
                            grounds: getValue(groundsField)

                        });

                    });

                    if (page < totalPages) {
                        return readPage(page + 1);
                    }

                });
            }

            readPage(1).then(function() {

                callback({
                    total: total,
                    pages: totalPages,
                    rows: allRows
                });

            }).catch(function(error) {

                callback({error: String(error)});

            });

        }
        catch(error) {

            callback({error: String(error)});

        }
    """)

    if not result or result.get("error"):
        raise Exception(f"Grid extraction failed: {result}")

    print(f"Total website records: {result['total']}")
    print(f"Pages processed: {result['pages']}")

    logger.info(f"Total website records: {result['total']}")
    logger.info(f"Pages processed: {result['pages']}")

    # ==================== PROCESS RECORDS ====================

    records = []

    for item in result["rows"]:

        full_name = item["full_name"]
        additional_info = item["additional_info"]
        address = item["address"]
        country = item["country"]
        from_date = item["from_date"]
        to_date = item["to_date"]
        grounds = item["grounds"]

        record = {

            "FULL_NAME": full_name,
            "CATEGORY": "F",
            "F_NAME": "",
            "M_NAME": "",
            "L_NAME": "",
            "ADDITIONAL_INFO": additional_info,
            "ADDRESS": address,
            "ADD_CITY": "",
            "ADD_COUNTRY": country,
            "Nationalities": "",
            "FROM_DATE": from_date,
            "TO_DATE": to_date,
            "STATUS": "Listed",
            "DETAILS": "WORLD BANK DEBARMENT RECORD",
            "GROUNDS": grounds,
            "SOURCE": "World Bank",
            "WEB_LINK": WEBSITE_URL,
            "REF_DATE": datetime.now().strftime("%d-%m-%Y"),
            "Rem1": "",
            "Rem2": "",
            "Rem3": "",
            "Remarks": ""

        }

        records.append(record)

    print(f"Firm records extracted: {len(records)}")
    logger.info(f"Firm records extracted: {len(records)}")

    # ==================== CREATE EXCEL ====================

    if records:

        df = pd.DataFrame(records, columns=COLUMNS)

        df.to_excel(OUTPUT_FILE, index=False)

        print("Excel file created successfully!")
        print(f"Output file: {OUTPUT_FILE}")

        logger.info("Excel file created successfully")
        logger.info(f"Output file: {OUTPUT_FILE}")

    else:

        print("No matching firm records found.")
        logger.warning("No matching firm records found")

except Exception as e:

    print(f"Error: {e}")
    logger.exception(f"World Bank automation error: {e}")

finally:

    if driver:

        try:
            driver.quit()
            print("Browser closed")

        except Exception:
            print("Browser already closed")

    logger.info("World Bank automation ended")
