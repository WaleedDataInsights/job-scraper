from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time
import csv

options = Options()
options.add_argument("--headless")

driver = webdriver.Chrome(options=options)
driver.get("https://jobs.lever.co/")

time.sleep(5)

links = set()

jobs = driver.find_elements(By.TAG_NAME, "a")
for job in jobs:
    href = job.get_attribute("href")
    if href and "/jobs/" in href:
        links.add(href)

with open("../data/raw/job_links.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["url"])
    for link in links:
        writer.writerow([link])

driver.quit()
print("Job links collected successfully!")
