Automated Invoice Data Extraction Bot

    This project is an End-to-End Intelligent Automation solution designed to digitize financial reporting. It automates the extraction of unstructured data from PDF invoices, structures it into a tabular format, and persistently saves the output as a CSV file.
    
    By creating a reliable pipeline from "Inbox" to "Final Report," this tool eliminates manual data entry, ensures auditability, and prepares data for immediate import into ERP systems or visualization tools (e.g., PowerBI, Tableau).

🚀 Key Features

    Batch Processing: Iteratively processes dynamic file loads within the Inbox directory.
    
    Regex Pattern Matching: Uses flexible Regular Expressions to locate Invoice Numbers and Total Amounts regardless of document layout variations.
    
    Data Persistence: Automatically exports the final processed data to invoice_report.csv for downstream integration.
    
    Fault Tolerance: Implements error handling to ensure the bot continues processing the queue even if individual files are corrupted.
    
    ETL Capabilities: Extracts raw text, transforms it into structured data types, and loads it into a standard flat file.

🛠️ Technical Architecture

    Technologies Used

        Python 3.x: Core automation logic.
        
        pypdf: PDF text parsing and extraction.
        
        Pandas: Data staging, manipulation, and CSV export.
        
        Regular Expressions (Re): Unstructured text pattern recognition.
    
    Workflow Logic

        Ingestion: Scans the Inbox folder for new PDF documents.
        
        Extraction: Reads binary PDF data and converts it to a string format.
        
        Parsing: Applies Regex logic to identify key-value pairs (Invoice #, Amount).
        
        Staging: Appends clean data to a list of dictionaries.
        
        Loading: Converts the list to a Pandas DataFrame and exports to invoice_report.csv.