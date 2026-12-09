import os
import sys
import json
import logging
import tempfile
import configparser
from datetime import datetime

import requests
import pandas as pd


# ============================================================
# NSE WEBSITE DETAILS
# ============================================================

URL = "https://www.nseindia.com/api/download-ap-cancellation"

HEADERS = {
    "accept": "*/*",
    "accept-language": "en-US,en;q=0.9",
    "priority": "u=1, i",
    "referer": "https://www.nseindia.com/regulation/ap-cancellation",
    "sec-ch-ua": '"Google Chrome";v="153", "Not_A Brand";v="8", "Chromium";v="153"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"Windows"',
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "user-agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/153.0.0.0 Safari/537.36"
    ),
}


# ============================================================
# DOWNLOAD FILE
# ============================================================

def download_file(url, file_path, logger):
    print("==========================================")
    print("DOWNLOADING FILE")
    print("==========================================")

    url = url.strip()
    logger.info(f"Download URL: {url}")
    logger.info(f"File path: {file_path}")

    try:
        logger.info("Connecting to NSE file server...")
        response = requests.get(url, headers=HEADERS, timeout=(15, 60))
        logger.info(f"Status Code: {response.status_code}")
        response.raise_for_status()

        if not response.content:
            logger.error("The server returned an empty file.")
            return False

        with open(file_path, "wb") as file:
            file.write(response.content)

        logger.info("File downloaded successfully.")
        logger.info(f"Saved as: {file_path}")
        logger.info(f"File size: {len(response.content)} bytes")
        return True

    except requests.exceptions.Timeout:
        logger.error("File download timed out. Please try again.")
        return False
    except requests.exceptions.RequestException as error:
        logger.error(f"File download failed: {error}")
        return False
    except OSError as error:
        logger.error(f"Could not save the downloaded file: {error}")
        return False


# ============================================================
# CLEAN AP NAME
# ============================================================

def clean_name(name):
    name = str(name).strip().lower()
    name = name.replace("ltd.", "limited")
    name = name.replace("ltd", "limited")
    name = name.replace("pvt.", "private")
    name = name.replace("pvt", "private")
    return name


# ============================================================
# FIND CATEGORY
# ============================================================

def get_category(name):
    name = str(name).lower()

    company_words = [
        "limited", "private", "llp", "company", "corp",
        "corporation", "finserv", "securities", "capital",
        "financial", "investment", "investments", "advisors",
        "advisers", "consultants", "consultancy", "associates",
        "enterprise", "enterprises", "trading", "wealth",
        "management", "services", "solution", "solutions",
        "broking", "stock", "research"
    ]

    if any(word in name for word in company_words):
        return "E"
    return "P"


# ============================================================
# MAIN APPLICATION
# ============================================================

def main():

    # --------------------------------------------------------
    # STARTUP AND APPLICATION PATHS
    # --------------------------------------------------------

    print("==========================================")
    print("PROGRAM STARTED")
    print("==========================================")

    if getattr(sys, "frozen", False):
        EXE_FOLDER = os.path.dirname(os.path.abspath(sys.executable))
    else:
        EXE_FOLDER = os.path.dirname(os.path.abspath(__file__))

    CONFIG_FILE = os.path.join(EXE_FOLDER, "config.ini")

    # Use the EXE folder first. If it is protected, try other
    # writable locations. No fixed drive or username is used.
    OUTPUT_FOLDER = None

    DOCUMENTS_FOLDER = os.path.join(
        os.path.expanduser("~"), "Documents", "NSE"
    )

    LOCAL_APP_DATA = os.environ.get("LOCALAPPDATA")
    if LOCAL_APP_DATA:
        LOCAL_APP_DATA_FOLDER = os.path.join(LOCAL_APP_DATA, "NSE")
    else:
        LOCAL_APP_DATA_FOLDER = None

    TEMP_FOLDER = os.path.join(tempfile.gettempdir(), "NSE")

    CANDIDATE_FOLDERS = [
        EXE_FOLDER,
        DOCUMENTS_FOLDER,
        LOCAL_APP_DATA_FOLDER,
        TEMP_FOLDER
    ]

    for folder in CANDIDATE_FOLDERS:
        if not folder:
            continue
        try:
            os.makedirs(folder, exist_ok=True)
            test_file = os.path.join(folder, "nse_write_test.tmp")
            with open(test_file, "w", encoding="utf-8") as file:
                file.write("test")
            os.remove(test_file)
            OUTPUT_FOLDER = folder
            break
        except OSError:
            continue

    # Ask for a folder only if every automatic location fails.
    while OUTPUT_FOLDER is None:
        print("No writable output folder was found automatically.")
        USER_FOLDER = input(
            "Enter a folder path where this application can save files: "
        ).strip().strip('"')

        if USER_FOLDER:
            try:
                os.makedirs(USER_FOLDER, exist_ok=True)
                test_file = os.path.join(USER_FOLDER, "nse_write_test.tmp")
                with open(test_file, "w", encoding="utf-8") as file:
                    file.write("test")
                os.remove(test_file)
                OUTPUT_FOLDER = USER_FOLDER
            except OSError:
                print("This folder is not writable. Enter another folder.")

    # --------------------------------------------------------
    # CONFIGURATION
    # --------------------------------------------------------

    TARGET_DATE = ""
    config = configparser.ConfigParser()

    if os.path.isfile(CONFIG_FILE):
        config.read(CONFIG_FILE, encoding="utf-8")
        if config.has_section("SETTINGS"):
            TARGET_DATE = config.get(
                "SETTINGS", "TARGET_DATE", fallback=""
            ).strip()

    # --------------------------------------------------------
    # DAILY APPLICATION FOLDER AND LOGGING
    # --------------------------------------------------------

    TODAY = datetime.now().strftime("%d-%m-%y")
    APPLICATION_FOLDER = os.path.join(
        OUTPUT_FOLDER, "application_" + TODAY
    )
    os.makedirs(APPLICATION_FOLDER, exist_ok=True)

    LOG_FILE = os.path.join(
        APPLICATION_FOLDER, "application_" + TODAY + ".log"
    )

    logger = logging.getLogger("NSE")
    logger.setLevel(logging.INFO)
    logger.handlers.clear()
    logger.propagate = False

    log_format = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s"
    )

    file_handler = logging.FileHandler(
        LOG_FILE, mode="a", encoding="utf-8"
    )
    file_handler.setFormatter(log_format)

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(log_format)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    logger.info("==========================================")
    logger.info("PROGRAM STARTED")
    logger.info("==========================================")
    logger.info(f"Application/EXE folder: {EXE_FOLDER}")
    logger.info(f"Configuration file: {CONFIG_FILE}")
    logger.info(f"Output folder selected: {OUTPUT_FOLDER}")
    logger.info(f"Log file: {LOG_FILE}")
    logger.info(f"Target Date: {TARGET_DATE}")

    if OUTPUT_FOLDER != EXE_FOLDER:
        logger.warning(
            "The EXE folder was not writable. Files will be saved "
            "in the selected fallback folder."
        )

    if os.path.isfile(CONFIG_FILE):
        logger.info("Config file found.")
    else:
        logger.warning(
            "Config file not found. The latest NSE report will be downloaded."
        )

    # --------------------------------------------------------
    # SELECT NSE REPORT
    # --------------------------------------------------------

    if TARGET_DATE:
        logger.info(f"Date entered in config: {TARGET_DATE}")

        try:
            DATE_PART = datetime.strptime(
                TARGET_DATE, "%d-%m-%Y"
            ).strftime("%d%m%Y")
        except ValueError:
            logger.error("Invalid TARGET_DATE format in config.ini.")
            logger.error("Please use DD-MM-YYYY.")
            return

        FILE_NAME = (
            "List_of_AP_Cancelled_by_Members_on_account_of_"
            "Disciplinary_Reasons_" + DATE_PART + ".xlsx"
        )
        FILE_URL = (
            "https://nsearchives.nseindia.com/ap_cancellation/"
            + FILE_NAME
        )

        logger.info("Selecting date-wise NSE report.")
        logger.info(f"Requested file: {FILE_NAME}")

    else:
        logger.info("No date entered in config. Fetching latest NSE report.")

        try:
            response = requests.get(
                URL, headers=HEADERS, timeout=(15, 60)
            )
            logger.info(f"API Status Code: {response.status_code}")
            response.raise_for_status()

            DATA_DICT = response.json()
            logger.info(
                f"API Response: {json.dumps(DATA_DICT, indent=4)}"
            )

            FILE_NAME = DATA_DICT.get("fileName", "").strip()
            FILE_URL = DATA_DICT.get("fileUrl", "").strip()

            if not FILE_NAME or not FILE_URL:
                logger.error("Latest report details were not available.")
                return

            logger.info(f"Latest file selected: {FILE_NAME}")

        except requests.exceptions.RequestException as error:
            logger.error(f"NSE API request failed: {error}")
            return
        except (ValueError, json.JSONDecodeError) as error:
            logger.error(f"Invalid NSE API response: {error}")
            return

    # --------------------------------------------------------
    # FILE PATHS AND SAFE CLEANUP
    # --------------------------------------------------------

    INPUT_FILE = os.path.join(
        OUTPUT_FOLDER, os.path.basename(FILE_NAME)
    )
    OUTPUT_FILE_NAME = (
        os.path.splitext(os.path.basename(FILE_NAME))[0]
        + "_cleaned.xlsx"
    )
    OUTPUT_FILE = os.path.join(OUTPUT_FOLDER, OUTPUT_FILE_NAME)

    logger.info(f"Input file: {INPUT_FILE}")
    logger.info(f"Output file: {OUTPUT_FILE}")

    # Delete only the two files this run will recreate.
    # Other Excel files in the folder are left untouched.
    for OLD_FILE in [INPUT_FILE, OUTPUT_FILE]:
        if os.path.isfile(OLD_FILE):
            try:
                os.remove(OLD_FILE)
                logger.info(f"Deleted previous generated file: {OLD_FILE}")
            except PermissionError:
                logger.error(
                    f"Please close this file before running again: {OLD_FILE}"
                )
                return
            except OSError as error:
                logger.error(f"Could not delete old file {OLD_FILE}: {error}")
                return

    # --------------------------------------------------------
    # DOWNLOAD SELECTED REPORT
    # --------------------------------------------------------

    DOWNLOAD_STATUS = download_file(FILE_URL, INPUT_FILE, logger)
    if not DOWNLOAD_STATUS:
        logger.error("Could not download the selected NSE report.")
        return

    # --------------------------------------------------------
    # READ NSE EXCEL FILE
    # --------------------------------------------------------

    logger.info("Reading NSE Excel file...")

    if not os.path.isfile(INPUT_FILE):
        logger.error("Downloaded Excel file was not found.")
        return

    try:
        df = pd.read_excel(INPUT_FILE, header=1)
    except Exception as error:
        logger.error(f"Could not read the downloaded Excel file: {error}")
        return

    if df.empty:
        logger.error("The downloaded Excel file contains no data.")
        return

    if len(df.columns) < 4:
        logger.error(
            "The downloaded Excel file does not have the expected columns."
        )
        return

    logger.info("Data loaded successfully.")
    logger.info(f"Rows: {len(df)}")
    logger.info(f"Columns: {len(df.columns)}")

    # --------------------------------------------------------
    # CLEAN AP NAMES
    # --------------------------------------------------------

    logger.info("Cleaning AP names...")
    df.iloc[:, 0] = df.iloc[:, 0].apply(clean_name)
    logger.info("AP names cleaned.")

    # --------------------------------------------------------
    # HARDCODED EXCEL FORMAT
    # --------------------------------------------------------

    logger.info("Creating hardcoded Excel format...")

    FORMAT_COLUMNS = [
        "FULL_NAME", "CATEGORY", "F_NAME", "M_NAME", "L_NAME",
        "GENDER", "DOB", "ADD_CITY", "ADD_COUNTRY", "State",
        "Nationalities", "ADDRESS", "Identity Number", "Identity Type",
        "REF_DATE", "DETAILS", "WEB_LINK", "VIOLATION_ID", "SOURCE",
        "Alias", "Associates", "MainActivity",
        "Citizenship information", "STATUS", "Rem1", "Rem2", "Rem3",
        "Remarks"
    ]

    NEW_DF = pd.DataFrame(columns=FORMAT_COLUMNS)

    # --------------------------------------------------------
    # CATEGORY
    # --------------------------------------------------------

    logger.info("Creating categories...")
    CATEGORY = df.iloc[:, 0].apply(get_category)

    # --------------------------------------------------------
    # CREATE OUTPUT DATA
    # --------------------------------------------------------

    logger.info("Creating output data...")

    NEW_DF["FULL_NAME"] = df.iloc[:, 0]
    NEW_DF["CATEGORY"] = CATEGORY
    NEW_DF["ADD_COUNTRY"] = "India"
    NEW_DF["Nationalities"] = "Indian"

    CANCELLATION_DATES = pd.to_datetime(
        df["AP Cancellation Date"],
        dayfirst=True,
        errors="coerce"
    )
    NEW_DF["REF_DATE"] = CANCELLATION_DATES.dt.strftime("%d-%m-%Y")

    NEW_DF["DETAILS"] = (
        "AUTHORISED PERSONS (AP) CANCELLED BY MEMBERS ON ACCOUNT OF "
        "DISCIPLINARY REASONS ; "
        "Name Of the Member within whom AP was Associated - "
        + df.iloc[:, 1].fillna("").astype(str)
        + " ; Status - "
        + df.iloc[:, 2].fillna("").astype(str)
        + " ; AP Cancellation Date - "
        + df.iloc[:, 3].fillna("").astype(str)
    )

    NEW_DF["WEB_LINK"] = (
        "https://www.nseindia.com/regulations/"
        "exchange-market-surveillance-regulatory-actions"
    )
    NEW_DF["VIOLATION_ID"] = "AP CXL DISCIPLIN RSN"
    NEW_DF["SOURCE"] = "AP CXL DISCIPLIN RSN"

    # --------------------------------------------------------
    # SAVE CLEANED EXCEL FILE
    # --------------------------------------------------------

    logger.info("Saving cleaned Excel file...")

    try:
        NEW_DF.to_excel(OUTPUT_FILE, index=False)
    except PermissionError:
        logger.error(
            "Could not save the output file. Close the Excel file and try again."
        )
        return
    except Exception as error:
        logger.error(f"Could not save the output Excel file: {error}")
        return

    logger.info("Data cleaned and saved successfully.")
    logger.info(f"Output file: {OUTPUT_FILE}")

    print("==========================================")
    print("PROGRAM COMPLETED")
    print("==========================================")
    logger.info("==========================================")
    logger.info("PROGRAM COMPLETED")
    logger.info("==========================================")


# ============================================================
# ENTRY POINT
# ============================================================

if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        logging.exception(f"Unexpected application error: {error}")
        print(f"Application error: {error}")

    