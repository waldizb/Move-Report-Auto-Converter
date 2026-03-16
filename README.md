# Move-Report-Auto-Converter
Automatically converts Grid Data CSV files into clean Excel reports. The script monitors a folder in real‑time — whenever a new CSV is dropped in, a report is generated instantly.
Features

Watches a folder for new CSV files
Extracts:

Display ID
Customer full name (normalized to uppercase)
Summary
Room number (auto‑extracted)
Target date


Creates an Excel report named:
YYYY‑MM‑DD_Report.xlsx
Runs continuously in the background
