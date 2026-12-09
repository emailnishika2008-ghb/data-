from selenium import webdriver
from selenium.webdriver.common.by import By
import requests

from pathlib import Path
from urllib.parse import urlparse

driver = webdriver.Chrome()

url = "https://www.nseindia.com/regulations/exchange-market-surveillance-regulatory-actions"
driver.get(url)

# Find PDF download link
pdf_link = driver.find_element(By.XPATH, '//a[@class="pdf-download-link"]')

# Get actual PDF URL
pdf_url = pdf_link.get_attribute("href")
pdf_path = Path(urlparse(pdf_url).path)
pdf_path.name
pdf_path.stem
pdf_path.suffix


print("PDF URL:", pdf_url)

# Download PDF
response = requests.get(
    pdf_url,
    headers={"User-Agent": "Mozilla/5.0"}
)

with open(""    , "wb") as file:
    file.write(response.content)

print("PDF downloaded successfully")

driver.quit()
