from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

import json
import time
import os
import pandas as pd

from get_excel_data import get_excel_data


ROWS_TO_CLEAN = 500
ROWS_TO_PROCESS_IN_SINGLE_REQUEST = 20


print("========== SCRIPT STARTED ==========")


# --------------------------------------------------
# 1. OPEN CHATGPT
# --------------------------------------------------

print("\n[1] Starting Chrome...")

driver = webdriver.Chrome()

print("[2] Chrome started successfully")

driver.get("https://chatgpt.com/")

print("[3] ChatGPT opened")

time.sleep(3)

print("[4] Current URL:", driver.current_url)


# --------------------------------------------------
# 2. FIND TEXTAREA
# --------------------------------------------------

print("\n[5] Searching for textarea...")

textarea = WebDriverWait(driver, 30).until(
    EC.presence_of_element_located(
        (By.XPATH, '//textarea[contains(@placeholder, "Ask")]')
    )
)

print("[6] Textarea found")


# --------------------------------------------------
# 3. GET EXCEL DATA
# --------------------------------------------------

print("\n[7] Calling get_excel_data()...")

json_data = get_excel_data()

print("[8] get_excel_data() completed")

print("[9] Total names received from Excel:", len(json_data))

print("[10] First 5 Excel records:")
print(json_data[:5])


# Only first 500
json_data = json_data[:ROWS_TO_CLEAN]

print("[11] Names selected for processing:", len(json_data))


# --------------------------------------------------
# 4. STORAGE
# --------------------------------------------------

all_data = []

print("[12] all_data list created")

batch_number = 0


# --------------------------------------------------
# FUNCTION TO GET ALL RESPONSES
# --------------------------------------------------

def get_responses():

    return driver.find_elements(
        By.XPATH,
        '//h4[contains(text(), "ChatGPT said")]/..//p'
    )


# --------------------------------------------------
# 5. PROCESS BATCHES
# --------------------------------------------------

for i in range(
    0,
    len(json_data),
    ROWS_TO_PROCESS_IN_SINGLE_REQUEST
):

    batch_number += 1

    print("\n")
    print("=" * 60)
    print("STARTING BATCH:", batch_number)
    print("=" * 60)

    batch = json_data[
        i:i + ROWS_TO_PROCESS_IN_SINGLE_REQUEST
    ]

    print("[13] Batch start index:", i)

    print(
        "[14] Batch end index:",
        i + len(batch)
    )

    print(
        "[15] Number of names in this batch:",
        len(batch)
    )

    print("[16] Batch data:")
    print(batch)


    # --------------------------------------------------
    # CREATE DATA WITH SR NO.
    # --------------------------------------------------

    batch_with_sr_no = []

    for position, name in enumerate(batch):

        sr_no = i + position + 1

        batch_with_sr_no.append({
            "Sr. No.": sr_no,
            "name": name
        })

    print("\n[17] Batch data with Sr. No.:")

    print(batch_with_sr_no)


    # --------------------------------------------------
    # CREATE JSON
    # --------------------------------------------------

    json_string = json.dumps({
        "name": batch_with_sr_no
    })

    print("\n[18] JSON string created")

    print("[19] JSON string:")
    print(json_string)


    # --------------------------------------------------
    # CREATE PROMPT
    # --------------------------------------------------

    prompt = f"""
* Remove salutations and prefixes such as `Mr`, `Mrs`, `Miss`, `Ms`, `Dr`, `Smt`, `Shri`, `Shree`, `Sri`, `Kumari`, etc.
* Remove relationship markers such as `S/O`, `D/O`, `W/O`, `SO`, `DO`, `WO`.
* Remove `Father`, `Wife`, or `Husband` references when they are part of the name information.
* Remove unnecessary special characters, punctuation, brackets, slashes, quotes, asterisks, colons, semicolons, and extra spaces.
* Remove trailing descriptors that are not part of the actual name, such as `Partner`, `Proprietor`, `Director`, `Proprietorship`, `Individual`, `Died`, and `Expired`.
* Separate multiple people when their names are joined together in a single cell.
* If multiple borrower names are present in one cell, split them into separate names.
* Remove serial numbers or numbering appearing before individual names.
* If a name contains a former or alternate name, remove the former/alternate name information when it is not part of the actual name.
* Preserve `HUF` when it is part of a legal entity name.
* Do not change the actual person's name unnecessarily.
* Do not add any name that is not present in the input.
* Ignore extra spaces before, after, or between names.
* Keep the original Sr. No. mapping for each input row.

Return ONLY valid JSON.

Now clean this data:

{json_string}
"""

    print("\n[20] Prompt created")

    print("[21] Prompt length:", len(prompt))


    # --------------------------------------------------
    # 6. INSERT PROMPT
    # --------------------------------------------------

    print("\n[22] Inserting prompt into textarea...")

    driver.execute_script("""
        const textarea = arguments[0];
        const text = arguments[1];

        textarea.focus();

        const setter = Object.getOwnPropertyDescriptor(
            HTMLTextAreaElement.prototype,
            'value'
        ).set;

        setter.call(textarea, text);

        textarea.dispatchEvent(
            new Event('input', { bubbles: true })
        );
    """, textarea, prompt)

    print("[23] Prompt inserted successfully")

    time.sleep(2)

    print("[24] Wait after inserting prompt completed")


    # --------------------------------------------------
    # 7. COUNT OLD RESPONSES
    # --------------------------------------------------

    old_responses = get_responses()

    old_response_count = len(old_responses)

    print(
        "[25] Responses before submitting batch:",
        old_response_count
    )


    # --------------------------------------------------
    # 8. SUBMIT PROMPT
    # --------------------------------------------------

    print("[26] Submitting prompt...")

    textarea.send_keys(Keys.ENTER)

    print(
        "[27] Prompt submitted. Waiting for NEW response..."
    )


    # --------------------------------------------------
    # 9. WAIT FOR NEW RESPONSE
    # --------------------------------------------------

    WebDriverWait(driver, 60).until(
        lambda d: len(get_responses()) > old_response_count
    )

    print("[28] New response detected")

    time.sleep(3)

    responses = get_responses()

    print(
        "[29] Total responses now:",
        len(responses)
    )

    print(
        "[30] Old response count:",
        old_response_count
    )


    # --------------------------------------------------
    # 10. GET LATEST RESPONSE
    # --------------------------------------------------

    response_element = responses[-1]

    print("[31] Latest response selected")


    # --------------------------------------------------
    # 11. GET RESPONSE TEXT
    # --------------------------------------------------

    response_text = response_element.get_attribute(
        "textContent"
    ).strip()

    print("\nRaw response:")

    print(response_text)


    # --------------------------------------------------
    # 12. CLEAN RESPONSE
    # --------------------------------------------------

    response_text = response_text.replace(
        "```json",
        ""
    ).replace(
        "```",
        ""
    ).strip()

    print("\nCleaned response:")

    print(response_text)


    # --------------------------------------------------
    # 13. CONVERT RESPONSE TO JSON
    # --------------------------------------------------

    try:

        data = json.loads(response_text)

        print("\nJSON parsed successfully")


        if isinstance(data, dict) and "name" in data:

            batch_output = data["name"]

            print(
                "[32] Output items received:",
                len(batch_output)
            )


            # --------------------------------------------------
            # 14. HANDLE MAPPED OUTPUT
            # --------------------------------------------------

            if isinstance(batch_output, list):

                for output_item in batch_output:

                    # ------------------------------------------
                    # CASE 1:
                    # ChatGPT returned:
                    # {"Sr. No.": 4, "name": "SANJAY MITTAL"}
                    # ------------------------------------------

                    if isinstance(output_item, dict):

                        sr_no = output_item.get(
                            "Sr. No.",
                            output_item.get("sr_no")
                        )

                        cleaned_name = output_item.get(
                            "name"
                        )

                        if sr_no is not None and cleaned_name:

                            original_index = int(sr_no) - 1

                            if (
                                original_index >= 0
                                and original_index < len(json_data)
                            ):

                                original_name = json_data[
                                    original_index
                                ]

                                all_data.append({
                                    "Sr. No.": sr_no,
                                    "Borrower Name": original_name,
                                    "Final Borrower Name": cleaned_name
                                })

                                print(
                                    "Mapped:",
                                    sr_no,
                                    "|",
                                    original_name,
                                    "->",
                                    cleaned_name
                                )


                    # ------------------------------------------
                    # CASE 2:
                    # ChatGPT returned only strings
                    # ------------------------------------------

                    elif isinstance(output_item, str):

                        all_data.append({
                            "Sr. No.": "",
                            "Borrower Name": "",
                            "Final Borrower Name": output_item
                        })


            print(
                "\n[33] Total mapped output rows so far:",
                len(all_data)
            )


        else:

            print("ERROR: 'name' key not found")

            print(data)


    except json.JSONDecodeError as e:

        print("\nERROR: Invalid JSON")

        print("JSON error:", e)

        print(response_text)


    # --------------------------------------------------
    # 15. BATCH COMPLETED
    # --------------------------------------------------

    print("\nBatch", batch_number, "completed")

    time.sleep(2)


# --------------------------------------------------
# 16. ALL BATCHES COMPLETE
# --------------------------------------------------

print("\n")

print("=" * 60)

print("ALL BATCHES COMPLETED")

print("=" * 60)


print(
    "[55] Total final output rows:",
    len(all_data)
)


# --------------------------------------------------
# 17. CREATE OUTPUT FOLDER
# --------------------------------------------------

print("\n[57] Creating output folder...")

folder = r"C:\Users\secma\Desktop\Nishika\Automation\chatgpt_json"

os.makedirs(
    folder,
    exist_ok=True
)

print("[58] Output folder ready")

print(
    "[59] Folder exists:",
    os.path.exists(folder)
)


# --------------------------------------------------
# 18. CREATE JSON FILE
# --------------------------------------------------

file_path = os.path.join(
    folder,
    "response.json"
)

print("[60] JSON output path:")

print(file_path)


print("[61] Writing JSON file...")


with open(
    file_path,
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        all_data,
        file,
        indent=4,
        ensure_ascii=False
    )


print("[62] JSON file written successfully")

print(
    "[63] JSON file exists:",
    os.path.exists(file_path)
)

print(
    "[64] JSON file size:",
    os.path.getsize(file_path),
    "bytes"
)


# --------------------------------------------------
# 19. CREATE FINAL EXCEL
# --------------------------------------------------

print("\n[65] Creating final Excel...")


if len(all_data) > 0:

    output_df = pd.DataFrame(all_data)


    # Remove empty fallback rows
    output_df = output_df[
        output_df["Final Borrower Name"].notna()
    ]


    output_df = output_df[
        output_df["Final Borrower Name"].astype(str).str.strip() != ""
    ]


    # --------------------------------------------------
    # SAVE ONLY REQUIRED COLUMNS
    # --------------------------------------------------

    output_df = output_df[
        [
            "Borrower Name",
            "Final Borrower Name"
        ]
    ]


    output_file = "cleaned_names.xlsx"


    output_df.to_excel(
        output_file,
        index=False
    )


    print(
        "[66] Excel created successfully!"
    )

    print(
        "[67] Number of output rows:",
        len(output_df)
    )

    print(
        "[68] Output file:",
        os.path.abspath(output_file)
    )


else:

    print(
        "[66] ERROR: No cleaned names received"
    )

    print(
        "[67] Excel was NOT created"
    )


# --------------------------------------------------
# 20. CLOSE BROWSER
# --------------------------------------------------

print("\n[76] Closing Chrome...")

driver.quit()

print("[77] Chrome closed")

print("\n========== SCRIPT FINISHED ==========")