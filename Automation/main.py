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


# --------------------------------
# 1. Launch Chrome
# --------------------------------
driver = webdriver.Chrome()

# Open ChatGPT
driver.get("https://chatgpt.com/")

print("ChatGPT opened")


# --------------------------------
# 2. Wait for the prompt textarea
# --------------------------------
textarea = WebDriverWait(driver, 30).until(
    EC.presence_of_element_located(
        (
            By.XPATH,
            '//textarea[contains(@placeholder, "Ask")]'
        )
    )
)

print("Textarea found")

json_data = get_excel_data()

json_data = json_data[:500]

all_data = []

for i in range(0, len(json_data), 20):

    batch = json_data[i:i + 20]

    json_string = json.dumps({
        "name": batch
    })

    print("\nJSON:")
    print(json_string)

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

Now clean this data:
 
{json_string}
"""
# --------------------------------
# 6. Click textarea and enter prompt
# --------------------------------
# --------------------------------
# 6. Enter prompt without pressing Enter
# --------------------------------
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

time.sleep(2)

print("Prompt entered")


# --------------------------------
# 7. Submit prompt
# --------------------------------
textarea.send_keys(Keys.ENTER)
time.sleep(3)

print("Prompt submitted. Waiting for response...")


# --------------------------------
# 8. Wait for response
# --------------------------------
response_element = WebDriverWait(driver, 30).until(
    EC.presence_of_element_located(
        (
            By.XPATH,
            '//h4[contains(text(), "ChatGPT said")]/..//p'
        )
    )
)


# --------------------------------
# 9. Get response text
# --------------------------------
response_text = response_element.get_attribute("textContent").strip()

print("\nRaw response:")
print(response_text)

# --------------------------------
# 10. Convert response to JSON
# --------------------------------
# 10. Convert response to JSON

try:

    data = json.loads(response_text)

    print("\nJSON successfully converted:")
    print(json.dumps(data, indent=4))

    print("\nDATA RECEIVED:")
    print(data)

except json.JSONDecodeError as e:

    print("\nResponse is not valid JSON")
    print("JSON error:", e)
# --------------------------------
# 11. Keep browser open
# --------------------------------
input("\nPress Enter to close...")

driver.quit()


# 12. Convert JSON to Python list

data_list = all_data

print("\nPython list:")
print(data_list)


# 13. Save JSON file

folder = r"C:\Users\secma\Desktop\Nishika\Automation\chatgpt_json"

os.makedirs(folder, exist_ok=True)

file_path = os.path.join(
    folder,
    "response.json"
)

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

print("\nJSON file created successfully!")
print("Location:")
print(file_path)



# 14. Create new Excel


df = pd.read_excel("data1.xlsx")

cleaned_names = all_data

print("Number of cleaned names:", len(cleaned_names))
print("Number of Excel rows:", len(df))

if len(cleaned_names) == len(df):

    df["Cleaned Name"] = cleaned_names

    df.to_excel("cleaned_names.xlsx", index=False)

    print("\nNew Excel created successfully!")

else:

    print("\nERROR: Cleaned names and Excel rows do not match.")




# 15. Close browser

driver.quit()
