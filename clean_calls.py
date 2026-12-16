import csv
with open("data/raw/tech_call_log.csv") as f:
    reader = csv.reader(f)
    header = next(reader)  # Skip the header row
    for row in reader:
        row[1] = row[1].strip().replace("#","").replace("WO","") 
        row[2] = row[2].strip().title() # Clean the third column (index 2)
        row[6] = row[6].replace("hrs","").strip() # Clean the seventh column (index 6)
        row[7] = row[7].replace("$","").replace(",","").strip()
        print(row)
