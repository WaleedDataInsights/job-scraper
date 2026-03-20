import requests
from bs4 import BeautifulSoup
import csv
import time

input_file = "../data/raw/job_links.csv"
output_file = "../data/final/jobs.csv"

jobs_data = []

with open(input_file, encoding="utf-8") as f:
    next(f)
    urls = [line.strip() for line in f]

for url in urls[:30]:
    try:
        r = requests.get(url)
        soup = BeautifulSoup(r.text, "html.parser")

        title = soup.find("h1").text.strip() if soup.find("h1") else "N/A"
        description = soup.get_text()[:800]

        jobs_data.append([title, url, description])

        time.sleep(1)

    except Exception as e:
        print("Error:", e)

with open(output_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Job Title", "URL", "Description"])
    writer.writerows(jobs_data)

print("Job data extracted successfully!")
