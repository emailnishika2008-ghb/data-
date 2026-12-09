
import os
import re
import sys
import logging
import configparser
import requests
import pandas as pd
import pdfplumber
from datetime import datetime


# ==================== SETTINGS ====================

if getattr(sys, "frozen", False):
    # When running EXE
    BASE_DIR = os.path.dirname(sys.executable)
else:
    # When running Python file
    BASE_DIR = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "bse"
    )

os.makedirs(BASE_DIR, exist_ok=True)

CONFIG_FILE = os.path.join(BASE_DIR, "config.ini")

config = configparser.ConfigParser()
config.read(CONFIG_FILE)

if os.path.isfile(CONFIG_FILE):
    if not config.has_section("SETTINGS"):
        raise ValueError("SETTINGS section missing in config.ini")

    print(f"Configuration loaded: {CONFIG_FILE}")
else:
    print("config.ini not found. Using default settings.")

DATE_FORMAT = config.get(
    "SETTINGS",
    "FORMAT",
    fallback="DD-MM-YYYY"
)

LOG_LEVEL = config.get(
    "SETTINGS",
    "LOG_LEVEL",
    fallback="INFO"
).upper()

DATE_FORMATS = {
    "DD-MM-YYYY": "%d-%m-%Y",
    "DD/MM/YYYY": "%d/%m/%Y",
    "YYYY-MM-DD": "%Y-%m-%d",
    "MM-DD-YYYY": "%m-%d-%Y"
}

OUTPUT_DATE_FORMAT = DATE_FORMATS.get(
    DATE_FORMAT,
    "%d-%m-%Y"
)

PDF_URL = "https://www.bseindia.com/downloads1/List_of_AP_Cancelled_by_Members.pdf"

PDF_FILE_NAME = "List_of_AP_Cancelled_by_Members.pdf"
OUTPUT_FILE_NAME = "List_of_AP_Cancelled_by_Members_cleaned.xlsx"

TODAY = datetime.now().strftime("%d-%m-%y")
CURRENT_TIME = datetime.now().strftime("%H-%M-%S")

APPLICATION_FOLDER = os.path.join(
    BASE_DIR,
    f"application_{TODAY}"
)

os.makedirs(APPLICATION_FOLDER, exist_ok=True)

LOG_FILE = os.path.join(
    APPLICATION_FOLDER,
    f"application_{TODAY}_{CURRENT_TIME}.log"
)


# ==================== LOGGING ====================

logging.basicConfig(
    level=getattr(logging, LOG_LEVEL, logging.INFO),
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(
            LOG_FILE,
            mode="a",
            encoding="utf-8"
        ),
        logging.StreamHandler()
    ],
    force=True
)

logger = logging.getLogger(__name__)

logger.info(f"Configuration File: {CONFIG_FILE}")
logger.info(f"Date Format: {DATE_FORMAT}")
logger.info(f"Log Level: {LOG_LEVEL}")
logger.info(f"Output Folder: {BASE_DIR}")
logger.info(f"Application Folder: {APPLICATION_FOLDER}")


# ==================== DOWNLOAD PDF ====================

def download_file(url, file_path):

    try:
        logger.info(f"Downloading BSE PDF: {url}")

        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        response = requests.get(
            url,
            headers=headers,
            timeout=60
        )

        logger.info(f"HTTP Status: {response.status_code}")

        response.raise_for_status()

        if not response.content.startswith(b"%PDF"):
            logger.error("Downloaded file is not a valid PDF.")
            return False

        with open(file_path, "wb") as file:
            file.write(response.content)

        logger.info(f"PDF downloaded successfully: {file_path}")
        logger.info(f"Downloaded file size: {len(response.content)} bytes")

        return True

    except Exception as error:
        logger.exception(f"PDF download failed: {error}")
        return False


# ==================== NORMALIZE HEADINGS ====================

def normalize_heading(value):

    value = str(value or "").strip().lower()
    value = re.sub(r"[^a-z0-9]+", " ", value)

    return re.sub(r"\s+", " ", value).strip()


# ==================== FIND COLUMN ====================

def find_column(columns, possible_names):

    for column in columns:

        normalized_column = normalize_heading(column)

        for possible_name in possible_names:

            if normalized_column == normalize_heading(possible_name):
                return column

    for column in columns:

        normalized_column = normalize_heading(column)

        for possible_name in possible_names:

            normalized_possible = normalize_heading(possible_name)

            if normalized_possible and normalized_possible in normalized_column:
                return column

    return None


# ==================== CHECK TABLE HEADER ====================

def is_header_row(normalized_cells):

    joined_heading = " ".join(normalized_cells)

    has_member = "member" in joined_heading

    has_ap = (
        "ap name" in joined_heading
        or "authorised person" in joined_heading
        or "authorized person" in joined_heading
    )

    has_status_or_date = (
        "status" in joined_heading
        or "cancellation" in joined_heading
        or "cancel date" in joined_heading
    )

    return (
        (has_member and (has_status_or_date or has_ap))
        or (
            "sr no" in joined_heading
            and (has_member or has_ap)
        )
    )


# ==================== EXTRACT PDF DATA ====================

def extract_pdf_data(pdf_file):

    logger.info(f"Reading BSE PDF: {pdf_file}")

    all_rows = []
    current_headers = None

    try:

        with pdfplumber.open(pdf_file) as pdf:

            logger.info(f"Total PDF Pages: {len(pdf.pages)}")

            for page_number, page in enumerate(pdf.pages, start=1):

                logger.info(f"Reading PDF Page: {page_number}")

                tables = page.extract_tables()

                if not tables:
                    logger.warning(f"No table detected on page {page_number}")
                    continue

                for table in tables:

                    if not table:
                        continue

                    for row in table:

                        if not row:
                            continue

                        cleaned_row = [
                            re.sub(
                                r"\s+",
                                " ",
                                str(cell or "")
                            ).strip()
                            for cell in row
                        ]

                        normalized_cells = [
                            normalize_heading(cell)
                            for cell in cleaned_row
                        ]

                        if is_header_row(normalized_cells):

                            current_headers = cleaned_row

                            logger.info(f"PDF headings detected: {current_headers}")
                            continue

                        if current_headers is None or not any(cleaned_row):
                            continue

                        if len(cleaned_row) < len(current_headers):

                            cleaned_row += [""] * (
                                len(current_headers) - len(cleaned_row)
                            )

                        cleaned_row = cleaned_row[:len(current_headers)]

                        all_rows.append(
                            dict(zip(current_headers, cleaned_row))
                        )

        if not all_rows:

            logger.error("No records extracted from PDF.")
            return pd.DataFrame()

        df = pd.DataFrame(all_rows)

        logger.info(f"Total extracted records: {len(df)}")
        logger.info(f"Extracted columns: {list(df.columns)}")

        return df

    except Exception as error:

        logger.exception(f"PDF extraction failed: {error}")
        return pd.DataFrame()


# ==================== CLEAN NAME ====================

def clean_name(name):

    name = str(name or "").strip()

    if name.lower() in ["nan", "none", "null"]:
        return ""

    name = re.sub(
        r"\bltd\.?\b",
        "limited",
        name,
        flags=re.IGNORECASE
    )

    name = re.sub(
        r"\bpvt\.?\b",
        "private",
        name,
        flags=re.IGNORECASE
    )

    name = re.sub(r"\s+", " ", name)

    return name.strip()


# ==================== CREATE CATEGORY ====================

def get_category(name):

    name = str(name).lower()

    entity_words = [
        "limited", "private", "llp", "company", "corp",
        "corporation", "finserv", "securities", "capital",
        "financial", "investment", "investments", "advisors",
        "advisers", "consultants", "consultancy", "associates",
        "enterprise", "enterprises", "trading", "wealth",
        "management", "services", "solution", "solutions",
        "broking", "stock", "research"
    ]

    if any(word in name for word in entity_words):
        return "E"

    if re.search(r"\bco\b", name):
        return "E"

    return "P"


# ==================== FORMAT CANCELLATION DATE ====================

def format_cancellation_date(value):

    if pd.isna(value):
        return ""

    value = str(value).strip()

    if value.lower() in ["", "nan", "none", "null", "-"]:
        return ""

    parsed_date = pd.to_datetime(
        value,
        dayfirst=True,
        errors="coerce"
    )

    if pd.isna(parsed_date):

        logger.warning(f"Unable to parse cancellation date: {value}")
        return ""

    return parsed_date.strftime(OUTPUT_DATE_FORMAT)


# ==================== CREATE OUTPUT EXCEL ====================

def create_output_excel(df, output_file):

    logger.info("Cleaning extracted BSE data...")

    if df.empty:
        logger.error("No data available for Excel creation.")
        return False

    name_column = find_column(
        df.columns,
        [
            "AP Name",
            "Authorised Person Name",
            "Authorized Person Name",
            "Client Name",
            "Name of AP",
            "Name"
        ]
    )

    member_column = find_column(
        df.columns,
        [
            "Member Name",
            "Name of Member",
            "Name Of the Member within whom AP was Associated",
            "Member"
        ]
    )

    status_column = find_column(
        df.columns,
        ["Status", "AP Status"]
    )

    date_column = find_column(
        df.columns,
        [
            "AP Cancellation Date",
            "Cancellation Date",
            "Can Date",
            "Cancel Date",
            "Date of Cancellation",
            "Date of AP Cancellation",
            "Date"
        ]
    )

    if name_column is None and len(df.columns) > 0:

        name_column = df.columns[0]

        logger.warning(f"Using first column as AP name: {name_column}")

    if name_column is None:

        logger.error("Could not identify AP name column.")
        return False

    logger.info(f"AP Name Column: {name_column}")
    logger.info(f"Member Column: {member_column}")
    logger.info(f"Status Column: {status_column}")
    logger.info(f"Cancellation Date Column: {date_column}")

    df[name_column] = df[name_column].apply(clean_name)

    df = df[
        df[name_column].astype(str).str.strip() != ""
    ].copy()

    if df.empty:

        logger.error("No valid AP names found.")
        return False

    logger.info(f"Rows after cleaning: {len(df)}")

    # ==================== HARDCODED EXCEL FORMAT ====================

    format_columns = [
        "FULL_NAME",
        "CATEGORY",
        "F_NAME",
        "M_NAME",
        "L_NAME",
        "GENDER",
        "DOB",
        "ADD_CITY",
        "ADD_COUNTRY",
        "State",
        "Nationalities",
        "ADDRESS",
        "Identity Number",
        "Identity Type",
        "REF_DATE",
        "DETAILS",
        "WEB_LINK",
        "VIOLATION_ID",
        "SOURCE",
        "Alias",
        "Associates",
        "MainActivity",
        "Citizenship information",
        "STATUS",
        "Rem1",
        "Rem2",
        "Rem3",
        "Remarks"
    ]

    new_df = pd.DataFrame(
        index=range(len(df)),
        columns=format_columns
    )

    new_df["FULL_NAME"] = df[name_column].values

    new_df["CATEGORY"] = (
        df[name_column].apply(get_category).values
    )

    new_df["ADD_COUNTRY"] = "India"
    new_df["Nationalities"] = "Indian"

    # ==================== CANCELLATION DATE ====================

    if date_column:

        cancellation_dates = df[date_column].apply(
            format_cancellation_date
        )

        new_df["REF_DATE"] = cancellation_dates.values

        logger.info("Cancellation dates formatted.")

        logger.info(
            f"Non-empty cancellation dates: {(cancellation_dates != '').sum()}"
        )

    else:

        logger.warning("Cancellation date column not found.")

    # ==================== DETAILS ====================

    details = []

    for _, row in df.iterrows():

        detail_parts = [
            "AUTHORISED PERSONS (AP) CANCELLED BY MEMBERS "
            "ON ACCOUNT OF DISCIPLINARY REASONS"
        ]

        if member_column:

            member_name = str(row[member_column]).strip()

            if member_name and member_name.lower() != "nan":

                detail_parts.append(
                    f"Member Name - {member_name}"
                )

        if status_column:

            status = str(row[status_column]).strip()

            if status and status.lower() != "nan":

                detail_parts.append(
                    f"Status - {status}"
                )

        if date_column:

            original_date = str(row[date_column]).strip()

            if original_date and original_date.lower() != "nan":

                detail_parts.append(
                    f"AP Cancellation Date - {original_date}"
                )

        details.append(" ; ".join(detail_parts))

    new_df["DETAILS"] = details

    # ==================== SOURCE INFORMATION ====================

    new_df["WEB_LINK"] = PDF_URL
    new_df["VIOLATION_ID"] = "AP CXL DISCIPLIN RSN"
    new_df["SOURCE"] = "AP CXL DISCIPLIN RSN"

    if status_column:
        new_df["STATUS"] = df[status_column].values

    # ==================== SAVE EXCEL ====================

    try:

        new_df.to_excel(
            output_file,
            index=False,
            engine="openpyxl"
        )

        logger.info("Excel file created successfully.")
        logger.info(f"Output file: {output_file}")
        logger.info(f"Final records: {len(new_df)}")

        return True

    except Exception as error:

        logger.exception(f"Excel creation failed: {error}")
        return False


# ==================== MAIN ====================

def main():

    logger.info("==========================================")
    logger.info("PROGRAM STARTED")
    logger.info("==========================================")

    input_file = os.path.join(BASE_DIR, PDF_FILE_NAME)
    output_file = os.path.join(BASE_DIR, OUTPUT_FILE_NAME)

    # ==================== DELETE OLD FILES ====================

    logger.info("Checking old generated files...")

    for file_path in [input_file, output_file]:

        if os.path.isfile(file_path):

            try:

                os.remove(file_path)

                logger.info(f"Deleted old file: {file_path}")

            except OSError as error:

                logger.error(f"Could not delete file: {error}")
                return

    # ==================== DOWNLOAD PDF ====================

    if not download_file(PDF_URL, input_file):

        logger.error("Could not download BSE PDF.")
        return

    # ==================== EXTRACT PDF ====================

    df = extract_pdf_data(input_file)

    if df.empty:

        logger.error("No records extracted from BSE PDF.")
        return

    logger.info(f"PDF data loaded successfully: {len(df)} records")

    # ==================== CREATE EXCEL ====================

    if not create_output_excel(df, output_file):

        logger.error("Excel output creation failed.")
        return

    # ==================== COMPLETED ====================

    logger.info("==========================================")
    logger.info("PROGRAM COMPLETED")
    logger.info("==========================================")

    print("==========================================")
    print("PROGRAM COMPLETED")
    print("==========================================")
    print(f"PDF File: {input_file}")
    print(f"Excel File: {output_file}")
    print(f"Log File: {LOG_FILE}")


# ==================== ENTRY POINT ====================

if __name__ == "__main__":

    try:
        main()

    except Exception as error:

        logger.exception(f"Unexpected application error: {error}")
        print("ERROR: Application stopped. Check log file.")
