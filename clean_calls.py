import csv
with open("data/raw/tech_call_log.csv") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row[1].strip().replace("#","").replace("WO",""))  # Print the second column (index 1) with whitespace removed
    header = next(reader)  # Skip the header row
