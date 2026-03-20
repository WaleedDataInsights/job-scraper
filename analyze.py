import csv
from collections import Counter

file = "../data/final/jobs.csv"

titles = []

with open(file, encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        titles.append(row["Job Title"])

counter = Counter(titles)

print("Most common job titles:")
for title, count in counter.most_common(5):
    print(title, count)
