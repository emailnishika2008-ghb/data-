from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
# from selenium.common.exceptions import TimeoutException
import time
import pandas as pd
from datetime import datetime
import textwrap
import logging
import sys
import os
import unicodedata
import re

import unicodedata

def remove_accents(text):
    text = unicodedata.normalize("NFKD", text)
    return text.encode("ascii", "ignore").decode("ascii")

# Get executable/script name
if getattr(sys, "frozen", False):
    app_name = os.path.splitext(os.path.basename(sys.executable))[0]
    app_dir = os.path.dirname(sys.executable)
else:
    app_name = os.path.splitext(os.path.basename(sys.argv[0]))[0]
    app_dir = os.path.dirname(os.path.abspath(sys.argv[0]))

# Enable logs only if executable name contains "withlogs"
ENABLE_LOGS = "withlogs" in app_name.lower()

if ENABLE_LOGS:
    # Create logs folder if it doesn't exist
    logs_folder = os.path.join(app_dir, "logs")
    os.makedirs(logs_folder, exist_ok=True)

    log_file = os.path.join(logs_folder, "eu_most_wanted.log")
    # Or:
    # log_file = os.path.join(logs_folder, f"{app_name}.log")

    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )
else:
    logging.disable(logging.CRITICAL)

logging.info("=" * 80)
logging.info("EUMOSTWANTED SCRAPER STARTED")
logging.info("=" * 80)
def eu_most_wanted_people():
    options = webdriver.ChromeOptions()
    driver = webdriver.Chrome(options=options)

    # opening the site
    print("opening site")
    logging.info("Opening website")
    driver.get("https://eumostwanted.eu/")
    logging.info("Website opened successfully")
    print("site opened")

    wait = WebDriverWait(driver,2)

    # checking for total number of criminals
    criminals = wait.until(EC.presence_of_all_elements_located((By.XPATH, "//div[@class='wanted_teaser_quick_info']")))
    print(f"Number of Criminals Found {len(criminals)}")
    logging.info(f"Total profiles found : {len(criminals)}")
    time.sleep(1)

    

    items = []
    excel_path = "Eu_Most_Wanted.xlsx"

    try:
        old_df = pd.read_excel(excel_path)
        existing_links = set(old_df["WEB_LINK"])
    except:
        existing_links = set()

    for i in range(len(criminals)):
        

        criminals = wait.until(EC.presence_of_all_elements_located((By.XPATH, "//div[contains(@class,'wanted_teaser_quick_info')]")))

        print("going to fetch the details")

        
        criminal_details = criminals[i].find_element(By.XPATH, ".//div[@class='crime']")
        driver.execute_script("arguments[0].scrollIntoView({block:'center'});", criminal_details)
        criminal_details.click()
        # print(criminal_details.text)
        
        print("clicked to fetch details")
        url = driver.current_url
        print(url)
        
        logging.info("-"*80)
        logging.info(f"Processing profile {i+1}/{len(criminals)}")
        logging.info(f"URL : {url}")

        print("++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++")

        try:
            name_of_criminal = wait.until(EC.presence_of_element_located((By.XPATH, "//div[@class='field field--node-field-w-first-name field--name-field-w-first-name field--type-string field--label-hidden field__item']"))).text.strip()
            name_of_criminal = remove_accents(name_of_criminal)
            name_of_criminal = name_of_criminal.replace(",", " ").strip()
        except:
            name_of_criminal = ""
        print(f"Name of the Criminal: {name_of_criminal}")

        try:
            last_name, first_name = [x.strip() for x in name_of_criminal.split(",", 1)]
        except:
            last_name = name_of_criminal
            first_name = ""

        print(f"First Name: {first_name}")
        print(f"Last Name: {last_name}")

        try:
            wanted_by = wait.until(EC.presence_of_element_located((By.XPATH, "//div[@class='field field--node-field-enfast-country field--name-field-enfast-country field--type-entity-reference field--label-hidden field__item']"))).text.strip()
            wanted_by = wanted_by.replace("by ", "")
        except:
            wanted_by = ""
        print(f"Wanted {wanted_by}")

        alias = "" 

        try:
            alias = wait.until(EC.presence_of_element_located((By.XPATH, "//div[@class='field field--node-field-alias field--name-field-alias field--type-string field--label-inline clearfix']//div[@class='field__item']"))).text

            print("RAW:", repr(alias))

            alias = remove_accents(alias)
            alias = alias.replace(",", ";")
            alias = re.sub(r"\s*;\s*", "; ", alias).strip()

            print("AFTER ACCENTS:", repr(alias))

        except Exception as e:
            print(e)

        try:
            crime = wait.until(EC.presence_of_element_located((By.XPATH, "//div[@class='field field--node-field-crime field--name-field-crime field--type-entity-reference field--label-inline clearfix']//div[@class='field__items']"))).text.strip()
        except:
            crime = ""
        print(f"Crime: {crime}")

        try:
            sex = wait.until(EC.presence_of_element_located((By.XPATH, "//div[@class='field field--node-field-gender field--name-field-gender field--type-entity-reference field--label-inline clearfix']//div[@class='field__item']"))).text.strip()
        except:
            sex = ""
        print(f"Sex: {sex}")

        try:
            approx_height = wait.until(EC.presence_of_element_located((By.XPATH, "//div[@class='field field--node-field-approximate-height field--name-field-approximate-height field--type-string field--label-inline clearfix']//div[@class='field__item']"))).text.strip()
        except:
            approx_height = ""
        print(f"Approximate Height: {approx_height}")

        try:
            eye_colour = wait.until(EC.presence_of_element_located((By.XPATH, "//div[@class='field field--node-field-eye-colour field--name-field-eye-colour field--type-entity-reference field--label-inline clearfix']//div[@class='field__item']"))).text.strip()
        except:
            eye_colour = ""
        print(f"Eye Colour: {eye_colour}")

        try:
            identifiers = wait.until(EC.presence_of_element_located((By.XPATH, "//div[@class='field field--node-field-characteristics field--name-field-characteristics field--type-entity-reference field--label-inline clearfix']//div[@class='field__items']"))).text.strip()
        except:
            identifiers = ""
        print(f"Identifiers: {identifiers}")

        try:
            date_of_birth = wait.until(EC.presence_of_element_located((By.XPATH, "//div[@class='field field--node-field-date-of-birth field--name-field-date-of-birth field--type-datetime field--label-inline clearfix']//div[@class='field__item']"))).text.strip()
            dob = date_of_birth.split("(")[0].strip()
            age = date_of_birth.split("(")[1].replace("years)", "").strip()
            
            dob = datetime.strptime(dob, "%B %d, %Y").strftime("%d/%m/%Y")
            print(f"dob: {dob}")
            print(f"age: {age}")
        except:
            date_of_birth = ""
        print(f"Date of Birth: {date_of_birth}")

        try:
            nationality = wait.until(EC.presence_of_element_located((By.XPATH, "//div[@class='field field--node-field-nationality field--name-field-nationality field--type-entity-reference field--label-inline clearfix']//div[@class='field__items']"))).text.strip()
        except:
            nationality = ""
        print(f"Nationality: {nationality}")

        try:
            ethnic_origin = wait.until(EC.presence_of_element_located((By.XPATH, "//div[@class='field field--node-field-ethnic-origin field--name-field-ethnic-origin field--type-entity-reference field--label-inline clearfix']//div[@class='field__item']"))).text.strip()
        except:
            ethnic_origin = ""
        print(f"Ethnic Origin: {ethnic_origin}")

        try:
            language_spoken = wait.until(EC.presence_of_element_located((By.XPATH, "//div[@class='field field--node-field-languages field--name-field-languages field--type-entity-reference field--label-inline clearfix']//div[@class='field__items']"))).text.strip()
        except:
            language_spoken = ""
        print(f"Language Spoken: {language_spoken}")

        try:
            state_of_case = wait.until(EC.presence_of_element_located((By.XPATH, "//div[@class='field field--node-field-state-of-case field--name-field-state-of-case field--type-entity-reference field--label-inline clearfix']//div[@class='field__item']"))).text.strip()
        except:
            state_of_case = ""
        print(f"State of Case: {state_of_case}")

        try:
            published = wait.until(EC.presence_of_element_located((By.XPATH, "//div[@class='field field--node-field-w-last-name field--name-field-w-last-name field--type-string field--label-inline clearfix']//div[@class='field__item']"))).text.strip()
        except:
            published = ""
        print(f"Published: {published}")

        try:
            description = wait.until(EC.presence_of_element_located((By.XPATH, "//div[@class='body field field--node-body field--name-body field--type-text-with-summary field--label-hidden field__item']"))).text.strip()
            description = "\n".join(textwrap.wrap(description, width=100))

        except:
            description = ""
        print()
        print(f"{description}")
        print("+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++")
        # driver.back()

        if url in existing_links:
            print("Already present. Skipping...")
            logging.info(f"Profile already present in Excel : {url}")
            logging.info("Skipping profile")

            home_page = wait.until(EC.presence_of_element_located((By.XPATH, "(//div[@id='homeWanted'])[2]")))
            home_page.click()

            wait.until(EC.presence_of_all_elements_located((By.XPATH, "//div[@class='wanted_teaser_quick_info']")))

            continue

        details = (
                    f"Approximate Height - {approx_height}; Eye Colour - {eye_colour}; Identifiers - {identifiers}; Date Of Birth - {dob}; Nationality - {nationality}; Ethnic Origin - {ethnic_origin}; Language Spoken - {language_spoken}"
                )

        items.append({
            "FULL_NAME": name_of_criminal,
            "CATEGORY": "P",
            "F_NAME": "",
            "M_NAME": "",
            "L_NAME": "",
            # "First Name": first_name,
            # "Last Name": last_name,
            "GENDER": sex,
            # "Date of Birth": date_of_birth,
            "DOB": dob,
            "ADD_CITY": "",
            "ADD_COUNTRY": wanted_by,
            "State": "",
            "Nationalities": nationality,
            "Address": "",
            "Identity Number": "",
            "Identity Type": "",
            "REF_DATE": "",
            "DETAILS": details,


            # "DETAILS": age,
            # "Approximate Height": approx_height,
            # "Eye Colour": eye_colour,
            # "Identifiers": identifiers,
            "WEB_LINK": url,
            # "VIOLATION_ID": "",
            "SOURCE": "EUMostWanted",
            "Alias": alias,
            "Associates": "",
            
            "MainActivity": crime,
            # "Ethnic Origin": ethnic_origin,
            # "Language Spoken": language_spoken,

            "Citizenship information": "",
            "Status": "",
            "Rem1": f"STATE OF CASE - {state_of_case}",
            "Rem2": f"PUBLISHED - {published}",
            "Rem3": "",
            "Remarks": ""
            # "Description": description,
            
        })

        existing_links.add(url)

        home_page = wait.until(EC.presence_of_element_located((By.XPATH, "(//div[@id='homeWanted'])[2]")))
        home_page.click()

        wait.until(EC.presence_of_all_elements_located((By.XPATH, "//div[@class='wanted_teaser_quick_info']")))
        print("returned to home page")

        logging.info("New profile found")
        logging.info(f"Name : {name_of_criminal}")
        logging.info(f"URL : {url}")
        logging.info("Record added successfully")


    df = pd.DataFrame(items)
    #col name
    #col sorting
    new_df = pd.DataFrame(items)

    excel_path = "Eu_Most_Wanted.xlsx"

    try:
        old_df = pd.read_excel(excel_path)
    except:
        old_df = pd.DataFrame()

    # Combine old and new records
    final_df = pd.concat([old_df, new_df], ignore_index=True)

    # Remove duplicates based on WEB_LINK
    final_df.drop_duplicates(subset=["WEB_LINK"], inplace=True)

    try:
        final_df.to_excel(excel_path, index=False)
        print(f"Saved {len(new_df)} new records to {excel_path}")

    except PermissionError:
        print(f"Please close '{excel_path}' and run the script again.")
    
    logging.info("="*80)
    logging.info("SUMMARY")

    if len(new_df) == 0:
        logging.info("NO CHANGES DETECTED IN EXCEL FILE")
    else:
        logging.info(f"{len(new_df)} NEW RECORDS ADDED")
        logging.info("EXCEL FILE UPDATED SUCCESSFULLY")

    logging.info("SCRAPER COMPLETED SUCCESSFULLY")
    logging.info("="*80)

if __name__ == "__main__":
    eu_most_wanted_people()
    