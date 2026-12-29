SELECT c.Date, c.WO, c.Customer, c.Type, c.Hours, c.Parts,
       c.Hours * 125 + c.Parts AS Expected
FROM calls_clean c
WHERE c.Type IN ('repair','pm','install')
  AND c.WO NOT IN (SELECT WO FROM invoices_clean WHERE WO != '')
  AND c.WO != '24206'  -- billed on invoice 5247, hours were blank
  AND NOT EXISTS (
    SELECT 1 FROM invoices_clean i
    WHERE i.WO = ''
      AND i.Customer = c.Customer
      AND i.Amount * 1 = c.Hours * 125 + c.Parts
  )
ORDER BY c.Date;