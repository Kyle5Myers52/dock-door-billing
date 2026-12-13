import csv
with open("data/raw/tech_call_log.csv") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row[2].strip().title())  # Print the third column (index 2) with whitespace removed and title-cased
    header = next(reader)  # Skip the header row
