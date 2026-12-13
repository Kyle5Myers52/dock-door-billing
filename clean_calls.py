import csv
with open("data/raw/tech_call_log.csv") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)
        