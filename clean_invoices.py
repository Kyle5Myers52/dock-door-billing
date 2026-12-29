import csv
import re
from datetime import datetime
with open("data/raw/quickbooks_invoices.csv") as f:
    reader = csv.reader(f)
    header = next(reader)  # Skip the header row
    header.append("WO")  # Add a new column for the work order number
    clean_rows = []  # Initialize a list to store cleaned rows
    seen = set()  # Initialize a set to track seen rows
    for row in reader:
        if "".join(row).strip() == "":
            continue  # Check if the row is not empty
        row[2] = row[2].replace(", LLC","").strip()
        row[2] = row[2].replace("Redline Express LTL Inc","REDLINE EXPRESS LTL")  # Clean the third
        match = re.search(r"\d{5}", row[3])
        if match is not None:
            wo = match.group()  # Extract the 5-digit work order number
        else:
                wo = ""  # Set wo to an empty string if no match is found
        row.append(wo)
        row[4] = row[4].replace("$","").replace(",","").strip()  # Clean the fifth column (index 4)
        row[1] = datetime.strptime(row[1], "%m/%d/%Y").strftime("%Y-%m-%d")  # Convert the second column to YYYY-MM-DD format
        if tuple(row) in seen:
            continue  # Skip duplicate rows
        seen.add(tuple(row))  # Add the row to the set of seen rows
        clean_rows.append(row)
print(len(clean_rows))
with open("data/clean/invoices_clean.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(header)  # Write the header row
    writer.writerows(clean_rows)  # Write all cleaned rows