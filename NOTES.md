# Data Issues

## tech_call_log.csv
- Dates in mixed formats, some missing year
- Some rows missing work order numbers (e.g. Pioneer Feed and Grain)
- Work order numbers have different formats, some start with WO, some start with #
- Billed column is unreliable(Y, N, ?)
- Text formating is all over the place, some in all caps or lowercase
- Type has many spellings (repair, Repair, Service Call, REPAIR)
- Some rows have blank hours (e.g. Westside Lumber 6/2)
- Extra spaces before and after names ( Tri-County Distribution, Fairfield Fulfillment  ).
- Money in different formats $ ( 140.00 , $375.00, $ 85.00).
- Warranty rows mixed in with billable ones

### Counts from SQL
- The file has 319 rows
- 3 of them are completely blank, so there are 316 real calls
- 24 rows have no work order number, but that includes the 3 blank ones. The real figure is 21 calls.

#### quickbooks_invoices.csv
- Memo is in different formats (WO#24006, WO 24013, wo24027, Work order 24021, WO# 24029 - overhead door)
- Some Memos are completely blank
- Amount is in different formats ($ 1,000.00, 500.00, "5,350.00",$860.00)
- Customer names sometimes have , LLC added (30 of 229 invoices)
- SQLite import stores every column as text, so Amount and Hours need cleaning before any math
- Duplicate invoice: 5212 and 5213 are both WO24153 (Northgate, $4,600, both Paid). Call log confirms one job = $4,600 (6 hrs x $125 + $3,850 parts). Possible $4,600 overcharge to flag for Dave.

##### Counts from SQL
- Total of 229 invoices
- 26 out of 229 have a blank memo
- 56 out of 229 invoices have no WO number: 26 blank memos plus 30 'service' memos with only a description.