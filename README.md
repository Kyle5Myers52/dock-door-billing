# Dock Door Billing: Finding Work That Was Never Invoiced

A practice project using Python and SQL. **The company and all of the data are made up.**

## The problem

Midstate Dock & Door is a fictional 20-person company that repairs loading dock doors. Technicians log their calls in one place, and the office bills in QuickBooks. The owner wants to know how much work never got invoiced, and for which customers.

## The result

**27 of 254 billable calls were never invoiced, worth $15,580.** That is about 1 in 9.

The analysis also turned up a possible $4,600 double billing.

Read the full write-up, with all 27 jobs, in [SUMMARY.md](SUMMARY.md).

## What made it hard

The two files didn't line up, so they had to be cleaned before they could be compared.

| Problem | What I did |
|---|---|
| 319 call log rows, including blanks and duplicates | Cleaned down to 312 real calls |
| 5 date formats, some with no year | Converted to one format |
| 18 spellings of the job type | Grouped into 5 types |
| 65 spellings of customer names | Mapped to 38 customers |
| Work order numbers buried in invoice memos | Pulled out the 5-digit number |
| 56 invoices with no work order number | Matched by customer, amount and date |

## How it works

1. `clean_calls.py` cleans the technician call log.
2. `clean_invoices.py` cleans the QuickBooks export.
3. `fill_wo.sql` fills in 14 work order numbers missing from the call log.
4. `unbilled.sql` lists the billable calls that have no invoice.

The raw files are never changed. Cleaned copies go in `data/clean/`.

## The weekly check

![n8n workflow](workflow.png)

`unbilled_jobs_workflow.json` is an n8n workflow that runs every Monday at 7am. It reads the cleaned calls and invoices from a Google Sheet, finds billable calls with no invoice, and emails the list.

It lists 28 jobs instead of 27. The extra one (WO 24206, $220) was billed, but its invoice has no work order number and the call log has no hours, so the simpler check can't match it. Someone should look at it before billing.

## Run it yourself

You need Python 3 and SQLite. There is nothing else to install.

From the project folder:

```
python3 clean_calls.py
python3 clean_invoices.py
sqlite3 dock.db
```

Then, at the `sqlite>` prompt:

```
.import --csv data/clean/calls_clean.csv calls_clean
.import --csv data/clean/invoices_clean.csv invoices_clean
ALTER TABLE calls_clean RENAME COLUMN "WO #" TO WO;
ALTER TABLE calls_clean RENAME COLUMN "Parts $" TO Parts;
.read fill_wo.sql
.read unbilled.sql
```

The last command prints the 27 unbilled calls.

## Limits

- Billing is assumed to be $125 an hour plus parts. Warranty work and callbacks are free.
- 70 of the 227 billed calls were matched without a shared work order number, so those matches are very likely but not certain.
- The last few calls in October may have been invoiced after the export.

My working notes are in [NOTES.md](NOTES.md).

---

Kyle Myers, Myers System Integration LLC
