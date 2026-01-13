import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

# --- Setup ---
# Create the directory where the PDFs will land
output_dir = "Inbox"
os.makedirs(output_dir, exist_ok=True)
print(f"Generating PDFs into the '{output_dir}' folder...")


# --- PDF Generation Functions ---

def create_invoice_style_A(filename, inv_num, date_str, total_amt):
    """Creates a standard looking invoice layout."""
    c = canvas.Canvas(os.path.join(output_dir, filename), pagesize=letter)
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, 750, "ACME Corp Solutions")

    c.setFont("Helvetica", 12)
    c.drawString(50, 700, "Bill To: John Doe Enterprises")

    c.drawString(400, 700, f"Invoice Number: {inv_num}")
    c.drawString(400, 680, f"Date: {date_str}")

    c.line(50, 650, 550, 650)  # Draw a line

    c.drawString(50, 625, "Description")
    c.drawString(450, 625, "Amount")

    c.drawString(50, 600, "Service Fee - Automation Consultation")
    c.drawString(450, 600, "$150.00")

    c.drawString(50, 580, "Software License Q4")
    c.drawString(450, 580, "$300.00")

    c.setFont("Helvetica-Bold", 14)
    # The target data for your scraper:
    c.drawString(350, 500, "TOTAL AMOUNT DUE:")
    c.drawString(500, 500, f"${total_amt}")

    c.save()
    print(f"Created: {filename}")


def create_invoice_style_B(filename, inv_num, date_str, total_amt):
    """Creates a slightly different layout with different wording."""
    c = canvas.Canvas(os.path.join(output_dir, filename), pagesize=letter)
    c.setFont("Times-Bold", 18)
    c.drawCentredString(300, 770, "INVOICE")

    c.setFont("Times-Roman", 12)
    c.drawString(50, 720, f"Ref No: {inv_num}")
    # Using a different date format here (MM/DD/YYYY)
    c.drawString(50, 700, f"Issued Date: {date_str}")

    c.drawString(50, 650, "Details of Charges:")
    c.drawString(70, 620, "- Server Maintenance Check")

    # The target data is positioned differently
    c.setFont("Times-Bold", 12)
    c.drawString(50, 550, "Please Pay Total:")
    c.drawString(150, 550, f"${total_amt}")

    c.save()
    print(f"Created: {filename}")


def create_invoice_style_C(filename, inv_num, date_str, total_amt):
    """A messy layout with extra text, harder to scrape."""
    c = canvas.Canvas(os.path.join(output_dir, filename), pagesize=letter)
    c.setFont("Courier", 12)
    c.drawString(50, 750, "Emerson Vendor Services")

    c.drawString(50, 700, f"Invoice #{inv_num} is due upon receipt.")
    c.drawString(50, 680, f"Generated on: {date_str}")

    c.drawString(50, 600, "Items requested by department head.")
    c.drawString(50, 580, "Item 1: Cloud Storage (500GB) .... $50.50")
    c.drawString(50, 560, "Item 2: API Calls overage ........ $20.25")

    c.setFont("Courier-Bold", 14)
    c.drawString(50, 500, "Final Total: ")
    # No dollar sign here, just the number
    c.drawString(150, 500, f"{total_amt}")

    c.save()
    print(f"Created: {filename}")


# --- Execute Generation ---

# 1. Standard Invoice
create_invoice_style_A("invoice_001.pdf", "INV-2023-001", "2023-10-25", "450.00")

# 2. Different Layout & Date Format
create_invoice_style_A("invoice_004.pdf","INV-2023-004" ,"2023-10-26", "500.00")

create_invoice_style_A("invoice_005.pdf","INV-2023-005" ,"2023-10-21", "650.00")
print("\nDone! Check your 'Inbox' folder.")