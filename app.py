import os
from pypdf import PdfReader
import pandas as pd
import re


directory = "Inbox"
invoice_list = []

#take every file out of "Inbox" folder and reads the PDF
for name in os.listdir(directory):
    file_path = os.path.join(directory, name)
    if os.path.isfile(file_path):
        try:
            reader = PdfReader(file_path)
            page = reader.pages[0]
            text = page.extract_text()

            # Parsing logic

            # This regex searches for 'Invoice' or 'Ref', then grabs the next word
            inv_match = re.search(r'(Invoice|Ref).*?([A-Z0-9-]+)', text, re.IGNORECASE)
            invoice_num = inv_match.group(2) if inv_match else "N/A"


            # This searches for a Total Amount
            amount_match = re.search(r'TOTAL AMOUNT.*?:\s*\$?(\d+\.\d{2})', text, re.IGNORECASE)
            total_amount = amount_match.group(1) if amount_match else "0.00"



            # Store in a dictionary (one row of data)
            invoice_data = {
                "Filename": name,
                "Invoice Number": invoice_num,
                "Total Amount": total_amount,
                "Raw Text Snippet": text[:50]  # Just to see first 50 chars for debugging
            }

            invoice_list.append(invoice_data)
            print(f"Processed: {name}")

        except Exception as e:
            print(f"Error reading {name}: {e}")


df = pd.DataFrame(invoice_list)
print("\n--- Final Report ---")
print(df.to_string())
df.to_csv("Data_Invoices.csv")

