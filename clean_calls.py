import csv
type_map = {
    "preventive maint":"pm",
    "preventative maintenance":"pm",
    "installation":"install",
    "warranty - no charge":"warranty",
    "service call":"repair",
    "emergency repair":"repair",
    "call back":"callback",
    "callback/recheck":"callback",
    
    }
with open("data/raw/tech_call_log.csv") as f:
    reader = csv.reader(f)
    header = next(reader)  # Skip the header row
    for row in reader:
        row[1] = row[1].strip().replace("#","").replace("WO","") 
        row[2] = row[2].strip().title() # Clean the third column (index 2)
        row[6] = row[6].replace("hrs","").strip() # Clean the seventh column (index 6)
        row[7] = row[7].replace("$","").replace(",","").strip()
        row[4] = row[4].strip().lower()
        row[4] = type_map.get(row[4], row[4])  # Map the value using type_map, default to original if not found
        print(row)
