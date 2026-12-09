import json
import os
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


# Open ChatGPT
driver = webdriver.Chrome()

driver.get("https://chatgpt.com/")

time.sleep(5)

print("ChatGPT website opened")


# Find Ask anything
prompt_box = driver.find_element(
    By.XPATH,
    "//textarea"
)

print("Ask anything found")


# Type prompt
prompt = "provide a simple json, just json data inside {}"

prompt_box.send_keys(prompt)

print("Prompt typed")


# Submit prompt
prompt_box.send_keys(Keys.ENTER)

print("Prompt submitted")


# Wait for ChatGPT response
time.sleep(15)


# Get the page text
page_text = driver.find_element(
    By.TAG_NAME,
    "body"
).text

print("ChatGPT page text:")
print(page_text)


# Find the JSON from the page
start = page_text.rfind("{")
end = page_text.rfind("}")

if start == -1 or end == -1:
    print("JSON response not found")
    driver.quit()
    exit()

response_text = page_text[start:end + 1]

print("JSON response:")
print(response_text)


# Convert response to Python JSON
data = json.loads(response_text)

print("Converted to Python JSON")
print(data)


# Create folder
folder = r"C:\Users\secma\Desktop\Nishika\Automation\chatgpt_json"

os.makedirs(folder, exist_ok=True)


# Save JSON file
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
        data,
        file,
        indent=4,
        ensure_ascii=False
    )


print("JSON file created successfully!")
print("Saved at:", file_path)


# Close browser
driver.quit()