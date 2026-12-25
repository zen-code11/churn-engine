"""
- Downloads the real UCI online retail II dataset (around 1 million rows) to data/
- Cleans invalid rows while preserving real canceled orders ('C' invoices)
- Normalizes transactions into 3 MySQL tables: customers, invoices, invoice_items
- Builds composite indexes for fast analytical joins & window queries
"""
