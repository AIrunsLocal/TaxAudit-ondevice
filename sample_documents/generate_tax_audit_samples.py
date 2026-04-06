"""
Generate sample tax audit documents for Hybrid AI Demo
Shows client confidential data that NPU processes locally before Azure
"""

from fpdf import FPDF
from datetime import datetime
import os

class TaxAuditPDF(FPDF):
    def header(self):
        self.set_font('Helvetica', 'B', 10)
        self.set_text_color(100, 100, 100)
        self.cell(0, 10, 'CONFIDENTIAL - CLIENT TAX RECORDS', align='C')
        self.ln(15)
    
    def footer(self):
        self.set_y(-15)
        self.set_font('Helvetica', 'I', 8)
        self.set_text_color(128, 128, 128)
        self.cell(0, 10, f'Page {self.page_no()} | CONFIDENTIAL', align='C')

    def add_title(self, title):
        self.set_font('Helvetica', 'B', 16)
        self.set_text_color(139, 0, 0)  # Dark red for confidential
        self.cell(0, 12, title, new_x="LMARGIN", new_y="NEXT", align='C')
        self.ln(3)
    
    def add_section(self, title):
        self.set_font('Helvetica', 'B', 11)
        self.set_text_color(0, 51, 102)
        self.cell(0, 8, title, new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(0, 51, 102)
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(3)
    
    def add_body(self, text):
        self.set_font('Helvetica', '', 9)
        self.set_text_color(0, 0, 0)
        self.multi_cell(0, 5, text)
        self.ln(2)
    
    def add_pii_warning(self):
        self.set_fill_color(255, 230, 230)
        self.set_font('Helvetica', 'B', 9)
        self.set_text_color(139, 0, 0)
        self.cell(0, 8, '[!] CONTAINS PII - PROCESS ON-DEVICE ONLY', fill=True, align='C', new_x="LMARGIN", new_y="NEXT")
        self.ln(5)
    
    def add_table(self, headers, data, col_widths=None):
        if col_widths is None:
            col_widths = [190 / len(headers)] * len(headers)
        
        self.set_font('Helvetica', 'B', 8)
        self.set_fill_color(230, 240, 250)
        for i, header in enumerate(headers):
            self.cell(col_widths[i], 7, header, border=1, fill=True, align='C')
        self.ln()
        
        self.set_font('Helvetica', '', 8)
        for row in data:
            for i, cell in enumerate(row):
                self.cell(col_widths[i], 6, str(cell), border=1, align='C')
            self.ln()
        self.ln(3)


def create_client_tax_return():
    """Create sample client tax return with PII"""
    pdf = TaxAuditPDF()
    pdf.add_page()
    
    pdf.add_title("Corporate Tax Return - FY2025")
    pdf.add_pii_warning()
    
    pdf.add_section("Taxpayer Information")
    pdf.add_body("""Company Name: Acme Manufacturing Corporation
EIN: 12-3456789
Address: 1847 Industrial Boulevard, Suite 400
         Chicago, IL 60601
Contact: Robert J. Anderson, CFO
Phone: (312) 555-0147
Email: r.anderson@acmemfg.com

Filing Status: C Corporation
Fiscal Year End: December 31, 2025
Prior Year Adjusted Gross Income: $47,832,156""")
    
    pdf.add_section("Revenue Summary")
    pdf.add_table(
        ["Category", "Amount", "Prior Year", "Variance"],
        [
            ["Gross Sales", "$128,456,789", "$112,345,678", "+14.3%"],
            ["Returns/Allowances", "($2,345,678)", "($1,987,654)", "+18.0%"],
            ["Net Sales", "$126,111,111", "$110,358,024", "+14.3%"],
            ["Interest Income", "$456,789", "$389,456", "+17.3%"],
            ["Dividend Income", "$234,567", "$198,765", "+18.0%"],
            ["Other Income", "$1,234,567", "$987,654", "+25.0%"],
            ["Total Revenue", "$128,037,034", "$111,933,899", "+14.4%"],
        ],
        [50, 45, 45, 35]
    )
    
    pdf.add_section("Deductions and Expenses")
    pdf.add_table(
        ["Category", "Amount", "Deductible %", "Tax Benefit"],
        [
            ["Cost of Goods Sold", "$76,847,321", "100%", "$76,847,321"],
            ["Salaries & Wages", "$23,456,789", "100%", "$23,456,789"],
            ["Rent & Lease", "$4,567,890", "100%", "$4,567,890"],
            ["Interest Expense", "$1,234,567", "100%", "$1,234,567"],
            ["Depreciation", "$3,456,789", "100%", "$3,456,789"],
            ["R&D Credits", "$2,345,678", "Qualified", "$2,345,678"],
            ["Charitable", "$567,890", "10% Limit", "$567,890"],
            ["State/Local Taxes", "$2,987,654", "SALT Cap", "$10,000"],
        ],
        [50, 45, 40, 40]
    )
    
    pdf.add_section("Officers and Key Shareholders")
    pdf.add_body("""CONFIDENTIAL COMPENSATION DATA:

1. Robert J. Anderson, CFO
   SSN: XXX-XX-4521 | Compensation: $875,000 | Stock Options: 50,000 shares
   
2. Sarah M. Williams, CEO  
   SSN: XXX-XX-7834 | Compensation: $1,250,000 | Stock Options: 150,000 shares
   
3. Michael T. Chen, COO
   SSN: XXX-XX-2198 | Compensation: $725,000 | Stock Options: 40,000 shares

4. Jennifer K. Martinez, General Counsel
   SSN: XXX-XX-9876 | Compensation: $625,000 | Stock Options: 25,000 shares""")
    
    pdf.add_section("Bank Account Information")
    pdf.add_body("""Primary Operating Account:
Bank: First National Bank of Chicago
Account: ****4567
Routing: 071000013

Payroll Account:
Bank: Chase Business Banking
Account: ****8901
Routing: 021000021

Investment Account:
Brokerage: Morgan Stanley
Account: ****2345""")
    
    pdf.add_section("Tax Liability Calculation")
    pdf.add_table(
        ["Line Item", "Amount"],
        [
            ["Taxable Income", "$18,456,789"],
            ["Federal Tax Rate", "21%"],
            ["Gross Tax Liability", "$3,875,926"],
            ["R&D Tax Credit", "($492,592)"],
            ["Foreign Tax Credit", "($234,567)"],
            ["Other Credits", "($123,456)"],
            ["Net Tax Liability", "$3,025,311"],
            ["Estimated Payments", "($2,800,000)"],
            ["Tax Due/(Refund)", "$225,311"],
        ],
        [100, 75]
    )
    
    pdf.output("Tax_Return_Acme_Corp_FY2025.pdf")
    print("Created: Tax_Return_Acme_Corp_FY2025.pdf")


def create_client_financial_statements():
    """Create sample financial statements with sensitive data"""
    pdf = TaxAuditPDF()
    pdf.add_page()
    
    pdf.add_title("Audited Financial Statements")
    pdf.add_pii_warning()
    
    pdf.add_body("""Client: Acme Manufacturing Corporation
Period: Fiscal Year Ended December 31, 2025
Audit Firm: Deloitte & Touche LLP
Engagement Partner: James R. Thompson, CPA
Report Date: February 28, 2026""")
    
    pdf.add_section("Balance Sheet - Assets")
    pdf.add_table(
        ["Asset Category", "12/31/2025", "12/31/2024"],
        [
            ["Cash & Equivalents", "$23,456,789", "$18,765,432"],
            ["Accounts Receivable", "$15,678,901", "$12,345,678"],
            ["Inventory", "$8,901,234", "$7,654,321"],
            ["Prepaid Expenses", "$1,234,567", "$987,654"],
            ["Total Current Assets", "$49,271,491", "$39,753,085"],
            ["Property, Plant & Equip", "$45,678,901", "$42,345,678"],
            ["Less: Accum Depreciation", "($12,345,678)", "($9,876,543)"],
            ["Net PP&E", "$33,333,223", "$32,469,135"],
            ["Intangible Assets", "$5,678,901", "$4,567,890"],
            ["Total Assets", "$88,283,615", "$76,790,110"],
        ],
        [80, 50, 50]
    )
    
    pdf.add_section("Balance Sheet - Liabilities & Equity")
    pdf.add_table(
        ["Category", "12/31/2025", "12/31/2024"],
        [
            ["Accounts Payable", "$8,765,432", "$7,654,321"],
            ["Accrued Expenses", "$4,567,890", "$3,987,654"],
            ["Current Debt", "$5,000,000", "$5,000,000"],
            ["Total Current Liabilities", "$18,333,322", "$16,641,975"],
            ["Long-term Debt", "$15,000,000", "$20,000,000"],
            ["Deferred Tax Liability", "$2,345,678", "$1,987,654"],
            ["Total Liabilities", "$35,679,000", "$38,629,629"],
            ["Common Stock", "$10,000,000", "$10,000,000"],
            ["Retained Earnings", "$42,604,615", "$28,160,481"],
            ["Total Equity", "$52,604,615", "$38,160,481"],
        ],
        [80, 50, 50]
    )
    
    pdf.add_section("Income Statement")
    pdf.add_table(
        ["Category", "FY2025", "FY2024", "Change"],
        [
            ["Net Revenue", "$126,111,111", "$110,358,024", "+14.3%"],
            ["Cost of Sales", "($76,847,321)", "($68,234,567)", "+12.6%"],
            ["Gross Profit", "$49,263,790", "$42,123,457", "+16.9%"],
            ["Operating Expenses", "($28,456,789)", "($25,678,901)", "+10.8%"],
            ["Operating Income", "$20,807,001", "$16,444,556", "+26.5%"],
            ["Interest Expense", "($1,234,567)", "($1,456,789)", "-15.3%"],
            ["Pre-tax Income", "$19,572,434", "$14,987,767", "+30.6%"],
            ["Income Tax", "($3,025,311)", "($2,997,553)", "+0.9%"],
            ["Net Income", "$16,547,123", "$11,990,214", "+38.0%"],
        ],
        [55, 45, 45, 35]
    )
    
    pdf.add_section("Significant Transactions Requiring Review")
    pdf.add_body("""1. RELATED PARTY TRANSACTION (High Risk):
   Lease agreement with Anderson Properties LLC (owned by CFO's spouse)
   Annual rent: $1,234,567 - Above market rate suspected
   
2. UNUSUAL REVENUE RECOGNITION:
   Q4 2025 revenue spike of $12.3M - Large order from new customer
   Customer: Global Trading Partners Ltd (offshore entity)
   Payment terms: 180 days - Exceeds standard 30-day terms
   
3. EXECUTIVE COMPENSATION ADJUSTMENT:
   CEO bonus of $2.5M approved December 28, 2025
   Board resolution dated December 30, 2025 - Timing concern
   
4. INVENTORY WRITE-DOWN:
   $1.2M obsolete inventory write-off in December
   Physical count showed $800K discrepancy""")
    
    pdf.output("Financial_Statements_Acme_Corp_FY2025.pdf")
    print("Created: Financial_Statements_Acme_Corp_FY2025.pdf")


def create_employee_w2_data():
    """Create sample employee W-2 data with full PII"""
    pdf = TaxAuditPDF()
    pdf.add_page()
    
    pdf.add_title("Employee W-2 Summary Report")
    pdf.add_pii_warning()
    
    pdf.add_body("""Employer: Acme Manufacturing Corporation
EIN: 12-3456789
Tax Year: 2025
Total Employees: 247
Total W-2s Filed: 312 (includes terminated)""")
    
    pdf.add_section("Executive Compensation Detail")
    
    # Create detailed employee data with fake but realistic PII
    employees = [
        ("Williams, Sarah M.", "XXX-XX-7834", "CEO", "$1,250,000", "$125,000", "$312,500", "$18,750"),
        ("Anderson, Robert J.", "XXX-XX-4521", "CFO", "$875,000", "$87,500", "$218,750", "$13,125"),
        ("Chen, Michael T.", "XXX-XX-2198", "COO", "$725,000", "$72,500", "$181,250", "$10,875"),
        ("Martinez, Jennifer K.", "XXX-XX-9876", "GC", "$625,000", "$62,500", "$156,250", "$9,375"),
        ("Thompson, David L.", "XXX-XX-3456", "CTO", "$595,000", "$59,500", "$148,750", "$8,925"),
        ("Johnson, Patricia A.", "XXX-XX-6789", "VP Sales", "$485,000", "$48,500", "$121,250", "$7,275"),
        ("Kim, James H.", "XXX-XX-1234", "VP Ops", "$425,000", "$42,500", "$106,250", "$6,375"),
        ("Garcia, Maria L.", "XXX-XX-5678", "Controller", "$285,000", "$28,500", "$71,250", "$4,275"),
    ]
    
    pdf.add_table(
        ["Name", "SSN", "Title", "Wages", "401k", "Bonus", "SS Tax"],
        employees,
        [40, 25, 22, 28, 23, 28, 22]
    )
    
    pdf.add_section("Compensation Summary by Department")
    pdf.add_table(
        ["Department", "Headcount", "Total Wages", "Avg Salary", "Total Benefits"],
        [
            ["Executive", "8", "$5,265,000", "$658,125", "$1,053,000"],
            ["Finance", "24", "$2,156,000", "$89,833", "$431,200"],
            ["Operations", "87", "$5,742,000", "$66,000", "$1,148,400"],
            ["Sales", "45", "$4,275,000", "$95,000", "$855,000"],
            ["Engineering", "52", "$5,824,000", "$112,000", "$1,164,800"],
            ["HR & Admin", "31", "$1,984,000", "$64,000", "$396,800"],
            ["TOTAL", "247", "$25,246,000", "$102,210", "$5,049,200"],
        ],
        [35, 25, 40, 35, 40]
    )
    
    pdf.add_section("High Earner Analysis (>$200K)")
    pdf.add_body("""Total employees earning >$200,000: 18
Combined compensation: $8,456,000
Average compensation: $469,778
Highest single earner: $1,250,000 (CEO)

TAX AUDIT FOCUS AREAS:
- Verify executive compensation reasonableness (IRS scrutiny threshold)
- Review stock option valuations and exercise timing
- Confirm golden parachute limitations compliance
- Analyze 401(k) discrimination testing results""")
    
    pdf.add_section("Payroll Tax Reconciliation")
    pdf.add_table(
        ["Tax Type", "Wages Subject", "Rate", "Tax Due", "Tax Paid", "Variance"],
        [
            ["FICA SS (ER)", "$9,234,000", "6.2%", "$572,508", "$572,508", "$0"],
            ["FICA Med (ER)", "$25,246,000", "1.45%", "$366,067", "$366,067", "$0"],
            ["FUTA", "$25,246,000", "0.6%", "$151,476", "$148,234", "$3,242"],
            ["IL SUTA", "$25,246,000", "2.7%", "$681,642", "$681,642", "$0"],
        ],
        [35, 35, 20, 30, 30, 25]
    )
    
    pdf.add_body("""NOTE: FUTA variance of $3,242 requires investigation.
Possible causes: Late payment penalties, incorrect state credit calculation.
Recommend: Review Form 940 and state unemployment filings.""")
    
    pdf.output("Employee_W2_Summary_Acme_Corp_2025.pdf")
    print("Created: Employee_W2_Summary_Acme_Corp_2025.pdf")


def create_1099_vendor_analysis():
    """Create sample 1099 vendor analysis"""
    pdf = TaxAuditPDF()
    pdf.add_page()
    
    pdf.add_title("1099 Vendor Payment Analysis")
    pdf.add_pii_warning()
    
    pdf.add_body("""Client: Acme Manufacturing Corporation
Tax Year: 2025
Analysis Date: March 15, 2026
Prepared by: Tax Department""")
    
    pdf.add_section("1099-NEC Filings (Non-Employee Compensation)")
    
    vendors = [
        ("Anderson Properties LLC", "87-1234567", "$1,234,567", "Lease", "HIGH - Related Party"),
        ("TechConsult Partners", "45-6789012", "$456,789", "IT Services", "MEDIUM"),
        ("Legal Associates LLP", "23-4567890", "$234,567", "Legal", "LOW"),
        ("Marketing Dynamics Inc", "67-8901234", "$345,678", "Marketing", "LOW"),
        ("Global Logistics Co", "34-5678901", "$567,890", "Consulting", "MEDIUM"),
        ("Smith & Associates", "56-7890123", "$189,456", "Accounting", "LOW"),
        ("Offshore Tech Ltd", "N/A - Foreign", "$892,345", "Development", "HIGH - Foreign"),
        ("Contractor Network", "78-9012345", "$278,901", "Staffing", "MEDIUM"),
    ]
    
    pdf.add_table(
        ["Vendor Name", "EIN/TIN", "Amount Paid", "Category", "Risk Flag"],
        vendors,
        [45, 30, 30, 30, 40]
    )
    
    pdf.add_section("Vendor Risk Analysis - Flags for Review")
    
    pdf.add_body("""HIGH RISK - RELATED PARTY TRANSACTION:
Vendor: Anderson Properties LLC
EIN: 87-1234567
Amount: $1,234,567 (annual lease payment)
Relationship: Owned by spouse of CFO Robert Anderson
Issue: Monthly rent of $102,880 exceeds market rate of ~$75,000
       for comparable industrial space in Chicago area
Action: Obtain independent appraisal; document arm's length pricing

HIGH RISK - FOREIGN VENDOR:
Vendor: Offshore Tech Ltd
TIN: N/A (Foreign entity - British Virgin Islands)
Amount: $892,345
Issue: No Form W-8BEN on file; 30% withholding may apply
       Large payments to tax haven jurisdiction
Action: Verify withholding compliance; review transfer pricing""")
    
    pdf.add_section("Missing 1099 Analysis")
    pdf.add_body("""Potential unreported 1099 payments identified:

1. Cash payments to "John's Repair Service" - $12,500
   No W-9 on file, no 1099 issued
   
2. Credit card payments to consultants - $45,678
   Multiple small payments aggregating over threshold
   
3. Petty cash reimbursements - $8,900
   Miscoded as supplies instead of contractor payments

Total potential unreported: $67,078
Recommendation: Issue corrected 1099s, pay penalties""")
    
    pdf.add_section("1099-INT and 1099-DIV Summary")
    pdf.add_table(
        ["Type", "Count", "Total Amount", "Withholding"],
        [
            ["1099-INT (Interest)", "3", "$456,789", "$0"],
            ["1099-DIV (Dividends)", "5", "$234,567", "$0"],
            ["1099-B (Proceeds)", "12", "$1,234,567", "$0"],
        ],
        [60, 30, 45, 40]
    )
    
    pdf.output("1099_Vendor_Analysis_Acme_Corp_2025.pdf")
    print("Created: 1099_Vendor_Analysis_Acme_Corp_2025.pdf")


if __name__ == "__main__":
    print("Generating Tax Audit Sample Documents...")
    print("=" * 50)
    create_client_tax_return()
    create_client_financial_statements()
    create_employee_w2_data()
    create_1099_vendor_analysis()
    print("=" * 50)
    print("\nAll tax audit documents created successfully!")
    print("These documents contain SAMPLE confidential data.")
    print("Use for demo purposes only.")
