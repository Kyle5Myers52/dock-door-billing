# Data Issues

## tech_call_log.csv
- Dates in mixed formats, some missing year ( Jun 1, 2026-06-02, 06/06/2026, 6/2, 6/10/26)
- Some rows missing work order numbers (e.g. Pioneer Feed and Grain)
- Work order numbers have different formats, some start with WO, some start with #
- Billed column is unreliable(Y, N, ?)
- Text formating is all over the place, some in all caps or lowercase
- Type has many spellings (repair, Repair, Service Call, REPAIR)
- Some rows have blank hours (e.g. Westside Lumber 6/2)
- Extra spaces before and after names ( Tri-County Distribution, Fairfield Fulfillment  ).
- Money in different formats $ ( 140.00 , $375.00, $ 85.00).
- Warranty rows mixed in with billable ones
- 4 exact duplicate rows removed (WO 24045, 24046, 24058, 24175); 312 rows after removing 3 blank and 4 duplicates

### Counts from SQL
- The file has 319 rows
- 3 of them are completely blank, so there are 316 real calls
- 24 rows have no work order number, but that includes the 3 blank ones. The real figure is 21 calls.

## quickbooks_invoices.csv
- Memo is in different formats (WO#24006, WO 24013, wo24027, Work order 24021, WO# 24029 - overhead door)
- Some Memos are completely blank
- Amount is in different formats ($ 1,000.00, 500.00, "5,350.00",$860.00)
- Customer names sometimes have , LLC added (30 of 229 invoices)
- SQLite import stores every column as text, so Amount and Hours need cleaning before any math
- Duplicate invoice: 5212 and 5213 are both WO24153 (Northgate, $4,600, both Paid). Call log confirms one job = $4,600 (6 hrs x $125 + $3,850 parts). Possible $4,600 overcharge to flag for Dave.

### Counts from SQL
- Total of 229 invoices
- 26 out of 229 have a blank memo
- 56 out of 229 invoices have no WO number: 26 blank memos plus 30 'service' memos with only a description.

## customers_old_system.csv
- States are written in different formats(Ohio, Oh, oh, OH, Indiana, Ky, Kentucky)
- Some States have trailing spaces
- Phone numbers are written in different formats (260-225-3938, 5028569346, +1 502 612 5844)
- Some phones have extensions (x79)
- Created Dates are in different formats (2021-05-05, 07/12/2021,)
- Yes and No answers are written in different ways (Y, N, No, yes) and some blank
- Noticed that there's a test customer log (C-TEST)
- Same company listed twice with different CustIDs (e.g. Buckeye Cold Storage / Buckeye Cold Storage Inc., Redline Express LTL / REDLINE EXPRESS LTL)
- 5 addresses appear twice, so 5 companies are listed twice (44 rows = 43 real + C-Test; 38 unique companies)
- Same company listed twice (Bobs Appliance Outlet, Bluegrass Beverage Company)
- 4 kinds of different suffixes (Inc./LLC, Co, Company)

## Client Answers
- Warranty work and callbacks are free (not billable)
- Repairs, PMs and installs are billable at $125/hr labor plus parts
- Period is June–October 2026
- Every call gets a WO number; the office is supposed to put it in the QuickBooks memo but doesn't always
- Techs' Billed? column is unreliable
- PM contract doesn't change billing
- Service Call and Emergency Repair both count as Repair
- If the notes column says warranty it's free even when the type says billable 
- Checked, warranty only shows up in 37 rows, all of them warranty type
- Dates that have no year are from 2026

## Type Groups

### Repair
- REPAIR - 28
- Repair - 28
- repair - 26

### PM
- PM - 21
- Preventative Maintenance - 26
- Preventive Maint - 27
- pm - 13

### Install
- Install - 4
- Installation - 8
- install - 9

### Warranty
- Warranty - 7
- WARRANTY - no charge - 15
- warranty - 15

### Callback
- callback/recheck - 10
- Call back - 8
- Callback - 4

### Ask Dave
- Service Call - 40
- Emergency Repair - 27
- Invoices 5212 and 5213 both bill WO 24153 ($4,600 each). Billed twice?
- 8 billed calls had no hours in the call log
- 21 calls had no WO number

## Final Result

- 254 billable calls (repair, pm, install), June to October 2026
- 227 were invoiced, 27 were not
- Unbilled total: $15,580 (hours x $125 + parts)
  - Repairs: 17 calls, $9,250
  - PMs: 9 calls, $3,180
  - Installs: 1 call, $3,150 (Riverside, WO 24115)

### How calls were matched
- 157 by WO number
- 14 had no WO on the call, matched by customer, amount and date (fill_wo.sql)
- 55 had no WO on the invoice, matched by customer, amount and date
- 1 matched by hand: WO 24206 to invoice 5247 (hours were blank)


### Rebuild the tables
1. Import both files from data/clean into dock.db
2. Rename "WO #" to WO and "Parts $" to Parts
3. Run fill_wo.sql, then unbilled.sql