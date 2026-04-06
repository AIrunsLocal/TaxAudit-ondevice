"""
Generate sample PDF documents for On-Device AI Demo
Creates realistic sample documents for each analysis type
"""

from fpdf import FPDF
from datetime import datetime
import os

# Ensure output directory exists
os.makedirs(".", exist_ok=True)

class SamplePDF(FPDF):
    def header(self):
        self.set_font('Helvetica', 'B', 10)
        self.set_text_color(100, 100, 100)
        self.cell(0, 10, 'SAMPLE DOCUMENT FOR DEMO PURPOSES', align='C')
        self.ln(15)
    
    def footer(self):
        self.set_y(-15)
        self.set_font('Helvetica', 'I', 8)
        self.set_text_color(128, 128, 128)
        self.cell(0, 10, f'Page {self.page_no()}', align='C')

    def add_title(self, title):
        self.set_font('Helvetica', 'B', 18)
        self.set_text_color(0, 51, 102)
        self.cell(0, 15, title, ln=True, align='C')
        self.ln(5)
    
    def add_section(self, title):
        self.set_font('Helvetica', 'B', 12)
        self.set_text_color(0, 51, 102)
        self.cell(0, 10, title, ln=True)
        self.set_draw_color(0, 51, 102)
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(3)
    
    def add_body(self, text):
        self.set_font('Helvetica', '', 10)
        self.set_text_color(0, 0, 0)
        self.multi_cell(0, 6, text)
        self.ln(3)
    
    def add_table(self, headers, data):
        self.set_font('Helvetica', 'B', 9)
        self.set_fill_color(230, 240, 250)
        col_width = 190 / len(headers)
        for header in headers:
            self.cell(col_width, 8, header, border=1, fill=True, align='C')
        self.ln()
        
        self.set_font('Helvetica', '', 9)
        self.set_fill_color(255, 255, 255)
        for row in data:
            for cell in row:
                self.cell(col_width, 7, str(cell), border=1, align='C')
            self.ln()
        self.ln(5)


def create_audit_document():
    """Create sample audit/compliance review document"""
    pdf = SamplePDF()
    pdf.add_page()
    
    pdf.add_title("Internal Audit Report - Q1 2026")
    
    pdf.add_body(f"Report Date: {datetime.now().strftime('%B %d, %Y')}")
    pdf.add_body("Prepared by: Internal Audit Department")
    pdf.add_body("Classification: Internal Use Only")
    pdf.ln(5)
    
    pdf.add_section("1. Executive Summary")
    pdf.add_body("""This report presents the findings from the Q1 2026 internal audit of financial controls 
and compliance procedures. The audit covered revenue recognition, expense management, 
inventory controls, and regulatory compliance across all business units.

Overall Risk Assessment: MEDIUM
Areas requiring immediate attention: 3
Areas meeting compliance standards: 12""")
    
    pdf.add_section("2. Audit Findings Summary")
    pdf.add_table(
        ["Finding ID", "Category", "Risk Level", "Status"],
        [
            ["AUD-2026-001", "Revenue Recognition", "High", "Open"],
            ["AUD-2026-002", "Expense Approval", "Medium", "In Progress"],
            ["AUD-2026-003", "Inventory Count", "Low", "Closed"],
            ["AUD-2026-004", "Vendor Payments", "Medium", "Open"],
            ["AUD-2026-005", "Access Controls", "High", "In Progress"],
        ]
    )
    
    pdf.add_section("3. Detailed Findings")
    
    pdf.set_font('Helvetica', 'B', 10)
    pdf.cell(0, 8, "Finding AUD-2026-001: Revenue Recognition Timing", ln=True)
    pdf.add_body("""Description: Revenue was recognized in Q4 2025 for services not yet rendered. 
Approximately $2.3M in revenue was recorded prematurely.

Impact: Overstated Q4 2025 revenue; potential restatement required.

Root Cause: Inadequate review of service completion documentation before revenue booking.

Recommendation: Implement mandatory service completion verification before revenue recognition. 
Add secondary approval for transactions exceeding $500K.""")
    
    pdf.set_font('Helvetica', 'B', 10)
    pdf.cell(0, 8, "Finding AUD-2026-002: Expense Approval Bypass", ln=True)
    pdf.add_body("""Description: 47 expense reports totaling $89,000 were processed without proper 
manager approval during December 2025.

Impact: Potential unauthorized expenditures; control weakness.

Root Cause: System configuration allowed bypass during year-end processing crunch.

Recommendation: Remove bypass capability from expense system. Implement automated escalation 
for pending approvals exceeding 48 hours.""")
    
    pdf.add_section("4. Compliance Status")
    pdf.add_table(
        ["Regulation", "Status", "Last Review", "Next Review"],
        [
            ["SOX 404", "Compliant", "Jan 2026", "Jul 2026"],
            ["GDPR", "Compliant", "Mar 2026", "Sep 2026"],
            ["PCI-DSS", "Minor Issues", "Feb 2026", "Aug 2026"],
            ["HIPAA", "N/A", "-", "-"],
            ["ISO 27001", "Compliant", "Dec 2025", "Dec 2026"],
        ]
    )
    
    pdf.add_section("5. Recommendations")
    pdf.add_body("""1. Implement automated revenue recognition controls with service verification
2. Remove manual override capabilities from expense approval workflow
3. Conduct quarterly access reviews for financial systems
4. Enhance vendor payment verification procedures
5. Schedule remediation reviews for Q2 2026""")
    
    pdf.add_section("6. Management Response")
    pdf.add_body("""Management acknowledges the findings and commits to implementing all recommendations 
by end of Q2 2026. A dedicated task force has been assigned to address high-risk findings 
immediately. Progress updates will be provided monthly to the Audit Committee.""")
    
    pdf.output("Sample_Audit_Report.pdf")
    print("Created: Sample_Audit_Report.pdf")


def create_financial_document():
    """Create sample financial analysis document"""
    pdf = SamplePDF()
    pdf.add_page()
    
    pdf.add_title("Financial Performance Analysis")
    pdf.add_body("Fiscal Year 2025 Annual Review")
    pdf.add_body(f"Report Date: {datetime.now().strftime('%B %d, %Y')}")
    pdf.ln(5)
    
    pdf.add_section("1. Financial Highlights")
    pdf.add_body("""Key Performance Indicators for FY2025:
- Total Revenue: $847.3M (up 12.4% YoY)
- Gross Margin: 42.7% (up from 41.2%)
- Operating Income: $127.8M (up 18.2%)
- Net Income: $98.4M (up 15.6%)
- Free Cash Flow: $112.5M""")
    
    pdf.add_section("2. Revenue Breakdown by Segment")
    pdf.add_table(
        ["Segment", "FY2025 ($M)", "FY2024 ($M)", "Growth %"],
        [
            ["Enterprise Solutions", "412.5", "358.2", "+15.2%"],
            ["Professional Services", "234.8", "221.4", "+6.1%"],
            ["Cloud Platform", "156.3", "118.7", "+31.7%"],
            ["Support & Maintenance", "43.7", "55.6", "-21.4%"],
        ]
    )
    
    pdf.add_section("3. Expense Analysis")
    pdf.add_table(
        ["Category", "Amount ($M)", "% of Revenue", "Variance"],
        [
            ["Cost of Revenue", "485.3", "57.3%", "+2.1%"],
            ["R&D", "89.4", "10.6%", "+12.3%"],
            ["Sales & Marketing", "102.7", "12.1%", "+8.7%"],
            ["G&A", "42.1", "5.0%", "-3.2%"],
        ]
    )
    
    pdf.add_section("4. Balance Sheet Summary")
    pdf.add_body("""Assets:
- Cash and Equivalents: $234.5M
- Accounts Receivable: $156.8M (DSO: 67 days)
- Inventory: $45.2M
- Total Current Assets: $489.3M
- Total Assets: $892.7M

Liabilities:
- Accounts Payable: $67.4M
- Deferred Revenue: $123.6M
- Long-term Debt: $150.0M
- Total Liabilities: $412.8M

Shareholders' Equity: $479.9M""")
    
    pdf.add_section("5. Cash Flow Analysis")
    pdf.add_table(
        ["Category", "FY2025 ($M)", "FY2024 ($M)"],
        [
            ["Operating Activities", "145.8", "128.3"],
            ["Investing Activities", "-33.3", "-42.1"],
            ["Financing Activities", "-28.7", "-35.6"],
            ["Net Change in Cash", "83.8", "50.6"],
        ]
    )
    
    pdf.add_section("6. Key Ratios")
    pdf.add_table(
        ["Ratio", "FY2025", "FY2024", "Industry Avg"],
        [
            ["Current Ratio", "2.34", "2.18", "1.85"],
            ["Quick Ratio", "1.89", "1.72", "1.45"],
            ["Debt-to-Equity", "0.31", "0.38", "0.52"],
            ["ROE", "20.5%", "18.2%", "15.3%"],
            ["ROA", "11.0%", "9.8%", "8.7%"],
        ]
    )
    
    pdf.add_section("7. Outlook and Recommendations")
    pdf.add_body("""Strong performance in Cloud Platform segment (+31.7%) indicates successful 
strategic pivot. Decline in Support & Maintenance reflects planned transition to 
subscription model.

Recommendations:
1. Continue investment in Cloud Platform - highest growth potential
2. Monitor accounts receivable - DSO trending higher
3. Consider debt reduction given strong cash position
4. Evaluate acquisition opportunities in adjacent markets""")
    
    pdf.output("Sample_Financial_Analysis.pdf")
    print("Created: Sample_Financial_Analysis.pdf")


def create_legal_document():
    """Create sample legal document review"""
    pdf = SamplePDF()
    pdf.add_page()
    
    pdf.add_title("Contract Review Summary")
    pdf.add_body("Master Services Agreement Analysis")
    pdf.add_body(f"Review Date: {datetime.now().strftime('%B %d, %Y')}")
    pdf.ln(5)
    
    pdf.add_section("Contract Details")
    pdf.add_body("""Contract Type: Master Services Agreement (MSA)
Parties: Contoso Corporation ("Client") and Fabrikam Technologies ("Provider")
Contract Value: $4.2M over 3 years
Effective Date: April 1, 2026
Expiration Date: March 31, 2029
Renewal: Auto-renewal for successive 1-year terms""")
    
    pdf.add_section("Key Terms Summary")
    pdf.add_table(
        ["Term", "Provision", "Risk Level"],
        [
            ["Payment Terms", "Net 45 days", "Low"],
            ["Liability Cap", "12 months fees", "Medium"],
            ["Indemnification", "Mutual limited", "Medium"],
            ["Termination", "90 days notice", "Low"],
            ["IP Rights", "Client owns deliverables", "Low"],
            ["Non-Compete", "2 years post-term", "High"],
        ]
    )
    
    pdf.add_section("Risk Assessment")
    
    pdf.set_font('Helvetica', 'B', 10)
    pdf.cell(0, 8, "HIGH RISK: Non-Compete Clause (Section 14.3)", ln=True)
    pdf.add_body("""The non-compete provision restricts Provider from working with competing 
clients in the same industry for 2 years after contract termination. This is unusually 
broad and may limit future business opportunities.

Recommendation: Negotiate to narrow scope to specific named competitors or reduce 
duration to 12 months.""")
    
    pdf.set_font('Helvetica', 'B', 10)
    pdf.cell(0, 8, "MEDIUM RISK: Liability Limitation (Section 8.2)", ln=True)
    pdf.add_body("""Liability cap of 12 months fees (~$1.4M) may be insufficient given 
contract scope. Cap does not apply to IP indemnification or confidentiality breaches.

Recommendation: Request carve-out for willful misconduct or negotiate higher cap 
for data breach scenarios.""")
    
    pdf.set_font('Helvetica', 'B', 10)
    pdf.cell(0, 8, "MEDIUM RISK: Audit Rights (Section 11.1)", ln=True)
    pdf.add_body("""Client has unlimited audit rights with only 5 business days notice. 
No cap on frequency or cost allocation.

Recommendation: Negotiate 30 days notice, limit to once per year, and require 
Client to bear costs unless material breach found.""")
    
    pdf.add_section("Compliance Considerations")
    pdf.add_body("""Data Protection: Contract includes GDPR-compliant DPA in Exhibit C.
Data Residency: All processing must occur within US/EU. Verify Provider infrastructure.
Insurance: Provider must maintain $5M cyber liability coverage.
Subcontractors: Require written approval for all subcontractors.""")
    
    pdf.add_section("Missing or Incomplete Provisions")
    pdf.add_body("""1. Force Majeure - No pandemic/epidemic coverage (post-COVID best practice)
2. Dispute Resolution - Silent on mediation before arbitration
3. Change Management - Process referenced but Exhibit not attached
4. SLA Credits - Calculation methodology not specified
5. Data Destruction - Timeline not specified for post-termination""")
    
    pdf.add_section("Recommended Actions")
    pdf.add_body("""Priority 1 (Before Signing):
- Negotiate non-compete scope reduction
- Add force majeure pandemic language
- Attach Change Management Exhibit

Priority 2 (Can Address in Amendment):
- Clarify SLA credit calculations
- Add data destruction timeline
- Limit audit frequency""")
    
    pdf.output("Sample_Legal_Contract_Review.pdf")
    print("Created: Sample_Legal_Contract_Review.pdf")


def create_general_document():
    """Create sample general business document"""
    pdf = SamplePDF()
    pdf.add_page()
    
    pdf.add_title("Strategic Planning Document")
    pdf.add_body("Digital Transformation Initiative - Phase 2")
    pdf.add_body(f"Document Date: {datetime.now().strftime('%B %d, %Y')}")
    pdf.ln(5)
    
    pdf.add_section("1. Executive Overview")
    pdf.add_body("""This document outlines the Phase 2 implementation plan for our enterprise 
digital transformation initiative. Building on the successful completion of Phase 1 
(infrastructure modernization), Phase 2 focuses on process automation, AI integration, 
and workforce enablement.

Timeline: Q2 2026 - Q4 2026
Budget: $3.8M
Sponsorship: CIO, COO""")
    
    pdf.add_section("2. Phase 1 Achievement Summary")
    pdf.add_table(
        ["Milestone", "Target", "Actual", "Status"],
        [
            ["Cloud Migration", "85%", "92%", "Exceeded"],
            ["Legacy Retirement", "12 systems", "12 systems", "Met"],
            ["Cost Reduction", "$1.2M/yr", "$1.4M/yr", "Exceeded"],
            ["Uptime SLA", "99.5%", "99.7%", "Exceeded"],
        ]
    )
    
    pdf.add_section("3. Phase 2 Objectives")
    pdf.add_body("""3.1 Process Automation
- Implement RPA for high-volume manual processes
- Target: 40% reduction in manual processing time
- Priority areas: Invoice processing, HR onboarding, Report generation

3.2 AI/ML Integration
- Deploy predictive analytics for demand forecasting
- Implement intelligent document processing
- Enable AI-assisted customer service

3.3 Workforce Enablement
- Roll out new collaboration platform
- Provide AI tools training to 500+ employees
- Establish Center of Excellence for continuous improvement""")
    
    pdf.add_section("4. Implementation Roadmap")
    pdf.add_table(
        ["Quarter", "Focus Area", "Key Deliverables"],
        [
            ["Q2 2026", "Foundation", "RPA platform, AI pilots"],
            ["Q3 2026", "Scale", "Production deployments"],
            ["Q4 2026", "Optimize", "Full rollout, training"],
        ]
    )
    
    pdf.add_section("5. Resource Requirements")
    pdf.add_body("""Team Structure:
- Program Manager: 1 FTE
- Technical Lead: 1 FTE
- RPA Developers: 3 FTE
- Data Scientists: 2 FTE
- Change Management: 1 FTE
- External Consultants: As needed

Technology Stack:
- RPA Platform: UiPath Enterprise
- AI/ML: Azure Cognitive Services, OpenAI
- Analytics: Power BI, Databricks
- Collaboration: Microsoft 365, Teams""")
    
    pdf.add_section("6. Success Metrics")
    pdf.add_table(
        ["Metric", "Current", "Target", "Measurement"],
        [
            ["Process Cycle Time", "5 days", "2 days", "Monthly"],
            ["Manual Hours Saved", "0", "10,000/yr", "Quarterly"],
            ["Employee Satisfaction", "72%", "85%", "Survey"],
            ["Customer Response Time", "4 hours", "1 hour", "Weekly"],
        ]
    )
    
    pdf.add_section("7. Risk Management")
    pdf.add_table(
        ["Risk", "Probability", "Impact", "Mitigation"],
        [
            ["Change resistance", "High", "High", "Early engagement"],
            ["Technical complexity", "Medium", "High", "Phased approach"],
            ["Resource constraints", "Medium", "Medium", "Flex staffing"],
            ["Vendor dependency", "Low", "Medium", "Multi-vendor"],
        ]
    )
    
    pdf.add_section("8. Next Steps")
    pdf.add_body("""1. Secure Phase 2 budget approval (Due: April 15, 2026)
2. Finalize vendor selection for RPA platform (Due: April 30, 2026)
3. Complete detailed project plan (Due: May 15, 2026)
4. Kick off stakeholder communication campaign (Due: May 1, 2026)
5. Begin pilot implementations (Due: June 1, 2026)""")
    
    pdf.output("Sample_General_Business_Document.pdf")
    print("Created: Sample_General_Business_Document.pdf")


if __name__ == "__main__":
    print("Generating sample documents...")
    create_audit_document()
    create_financial_document()
    create_legal_document()
    create_general_document()
    print("\nAll sample documents created successfully!")
    print("Files are in the 'sample_documents' folder.")
