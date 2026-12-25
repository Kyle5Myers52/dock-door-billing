import csv
from datetime import datetime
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
shapes = ["%Y-%m-%d", "%m/%d/%Y", "%m/%d/%y", "%m/%d", "%b %d"] 
seen = set()  # Initialize a set to track seen rows
with open("data/raw/tech_call_log.csv") as f:
    reader = csv.reader(f)
    header = next(reader)  # Skip the header row
    for row in reader:
        if "".join(row).strip() == "":
         continue  # Check if the row is not empty
        row[1] = row[1].strip().replace("#","").replace("WO","") 
        row[2] = row[2].strip().title() # Clean the third column (index 2)
        row[6] = row[6].replace("hrs","").strip() # Clean the seventh column (index 6)
        row[7] = row[7].replace("$","").replace(",","").strip()
        row[4] = row[4].strip().lower()
        row[4] = type_map.get(row[4], row[4])  # Map the value using type_map, default to original if not found
        parsed = None
        for s in shapes:
            try:
                parsed = datetime.strptime(row[0], s)
                break
            except ValueError:
                pass
        if parsed is not None:       
            if parsed.year == 1900:
                parsed = parsed.replace(year=2026)
            row[0] = parsed.strftime("%Y-%m-%d")
        if tuple(row) in seen:
            continue  # Skip duplicate rows
        seen.add(tuple(row))  # Add the row to the set of seen rows
        print(row[2])


