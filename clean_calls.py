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
customer_map = {
    "Allen Paper":"Allen Paper Supply",
    "Atlas Moving":"Atlas Moving & Storage",
    "Atlas Moving And Storage":"Atlas Moving & Storage",
    "Bluegrass Beverage":"Bluegrass Beverage Co",
    "Bob'S Appliance":"Bob's Appliance Outlet",
    "Bob'S Appliance Outlet":"Bob's Appliance Outlet",
    "Buckeye Cold":"Buckeye Cold Storage",
    "Buckeyeld Storage":"Buckeye Cold Storage",
    "Central Ohio":"Central Ohio Beverage",
    "Eastgate Medical":"Eastgate Medical Supply",
    "Granite Tire":"Granite Tire Distributors",
    "Great Lakes":"Great Lakes Freight Terminal",
    "Gl Freight":"Great Lakes Freight Terminal",
    "Great Lakes Frt Terminal":"Great Lakes Freight Terminal",
    "Liberty Office":"Liberty Office Products",
    "Lakeshore Auto Parts Dc":"Lakeshore Auto Parts DC",
    "Midwest Pet":"Midwest Pet Supply",
    "Northgate Industrial":"Northgate Industrial Park",
    "Oakridge Flooring":"Oakridge Flooring Supply",
    "Ohio Valley":"Ohio Valley Grocers",
    "Pioneer Feed":"Pioneer Feed & Grain",
    "Pioneer Feed And Grain":"Pioneer Feed & Grain",
    "Prairie State":"Prairie State Logistics",
    "Redline Express":"REDLINE EXPRESS LTL",
    "Redline Express Ltl":"REDLINE EXPRESS LTL",
    "Riverside Food Whse":"Riverside Foods Warehouse",    
    "Riverside Foods":"Riverside Foods Warehouse",
    "Trident Electrical":"Trident Electrical Supply",
    "Union Cold":"Union Cold Chain",  
    "Unionld Chain":"Union Cold Chain",  
    } 

shapes = ["%Y-%m-%d", "%m/%d/%Y", "%m/%d/%y", "%m/%d", "%b %d"] 
seen = set()  # Initialize a set to track seen rows
clean_rows = []  # Initialize a list to store cleaned rows
with open("data/raw/tech_call_log.csv") as f:
    reader = csv.reader(f)
    header = next(reader)  # Skip the header row
    for row in reader:
        if "".join(row).strip() == "":
         continue  # Check if the row is not empty
        row[1] = row[1].strip().replace("#","").replace("WO","") 
        row[2] = row[2].strip().title() # Clean the third column (index 2)
        row[2] = customer_map.get(row[2], row[2])  # Map the value using customer_map, default to original if not found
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
        clean_rows.append(row)
print(len(clean_rows))
with open("data/clean/calls_clean.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(header)  # Write the header row
    writer.writerows(clean_rows)  # Write all cleaned rows

