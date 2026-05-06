"""
On-Device AI Demo Application
Showcasing hybrid AI capabilities on Copilot+ PCs with NPU acceleration

This is a demo / prototype / reference implementation.
"""

from flask import Flask, render_template, request, jsonify, send_from_directory
import os
import json
from datetime import datetime
from pathlib import Path
import threading
import tempfile

# PC Performance Monitor (sidebar)
try:
    from embed_monitor import monitor as pc_monitor
except ImportError:
    pc_monitor = None

# Document parsing imports - try PyMuPDF first (x64), fall back to pypdf (Arm64)
PDF_BACKEND = None
try:
    import fitz  # PyMuPDF - fast, x64 native
    PDF_BACKEND = "pymupdf"
except ImportError:
    pass
if not PDF_BACKEND:
    try:
        from pypdf import PdfReader  # Pure Python - Arm64 compatible
        PDF_BACKEND = "pypdf"
    except ImportError:
        pass
PDF_AVAILABLE = PDF_BACKEND is not None

try:
    from docx import Document as DocxDocument
    DOCX_AVAILABLE = True
except ImportError:
    DOCX_AVAILABLE = False

try:
    import openpyxl
    XLSX_AVAILABLE = True
except ImportError:
    XLSX_AVAILABLE = False

try:
    import xlrd
    XLS_AVAILABLE = True
except ImportError:
    XLS_AVAILABLE = False

# Windows COM automation for Excel (fallback)
try:
    import win32com.client
    import pythoncom
    WIN32_AVAILABLE = True
except ImportError:
    WIN32_AVAILABLE = False
    pythoncom = None


def detect_excel_format(filepath):
    """Detect if Excel file is old XLS or new XLSX format based on magic bytes"""
    try:
        with open(filepath, 'rb') as f:
            header = f.read(8)
        # OLE2 Compound Document (xls format)
        if header[:8] == b'\xD0\xCF\x11\xE0\xA1\xB1\x1A\xE1':
            return 'xls'
        # ZIP format (xlsx format)
        elif header[:4] == b'PK\x03\x04':
            return 'xlsx'
        else:
            return 'unknown'
    except:
        return 'unknown'


def extract_text_via_excel_com(filepath):
    """Extract text from Excel using Windows COM automation (works with any Excel format)"""
    if not WIN32_AVAILABLE:
        print("[COM] win32com not available")
        return None
    
    excel = None
    try:
        # Initialize COM on this thread (required for Flask multi-threading)
        pythoncom.CoInitialize()
        
        # COM requires absolute path
        abs_path = os.path.abspath(filepath)
        print(f"[COM] Attempting to open: {abs_path}")
        
        excel = win32com.client.Dispatch("Excel.Application")
        excel.Visible = False
        excel.DisplayAlerts = False
        
        wb = excel.Workbooks.Open(abs_path)
        text_parts = []
        
        for sheet_idx in range(1, wb.Sheets.Count + 1):
            sheet = wb.Sheets(sheet_idx)
            text_parts.append(f"\n--- Sheet: {sheet.Name} ---")
            
            used_range = sheet.UsedRange
            rows = []
            max_rows = min(500, used_range.Rows.Count)
            max_cols = min(50, used_range.Columns.Count)
            
            for r in range(1, max_rows + 1):
                row_values = []
                for c in range(1, max_cols + 1):
                    try:
                        cell = sheet.Cells(r, c)
                        # Try Value first, then Text
                        val = cell.Value
                        if val is None:
                            val = cell.Text
                        cell_value = str(val) if val else ""
                        row_values.append(cell_value.strip())
                    except:
                        row_values.append("")
                if any(v for v in row_values):
                    rows.append(" | ".join(row_values))
            
            text_parts.append("\n".join(rows))
        
        wb.Close(False)
        excel.Quit()
        pythoncom.CoUninitialize()
        
        result = "\n".join(text_parts).strip()
        print(f"[COM] Success - extracted {len(result)} chars")
        return result if result else None
    except Exception as e:
        print(f"[COM] Error: {e}")
        try:
            if excel:
                excel.Quit()
        except:
            pass
        try:
            pythoncom.CoUninitialize()
        except:
            pass
        return None


# Global state for lazy initialization
_npu_state = {
    "initialized": False,
    "available": False,
    "client": None,
    "model_id": "phi-4-mini",
    "endpoint": None,
    "lock": threading.Lock()
}

# Request lock to prevent concurrent NPU inference (NPU can only handle one request at a time)
_inference_lock = threading.Lock()

def init_npu():
    """Lazily initialize NPU/Foundry Local connection"""
    with _npu_state["lock"]:
        if _npu_state["initialized"]:
            return _npu_state["available"]
        
        _npu_state["initialized"] = True
        
        try:
            from foundry_local import FoundryLocalManager
            from openai import OpenAI
            
            print("Initializing Foundry Local...")
            manager = FoundryLocalManager("phi-4-mini")
            _npu_state["client"] = OpenAI(base_url=manager.endpoint, api_key=manager.api_key)
            _npu_state["model_id"] = manager.get_model_info("phi-4-mini").id
            _npu_state["endpoint"] = manager.endpoint
            _npu_state["available"] = True
            print(f"✓ Foundry Local initialized - Endpoint: {manager.endpoint}")
            return True
        except ImportError:
            print("⚠ foundry-local-sdk not installed - Running in demo mode")
            return False
        except Exception as e:
            print(f"⚠ Foundry Local not available: {e}")
            print("  Running in demo mode with mock responses")
            return False

# For template rendering - default to demo mode until initialized
NPU_AVAILABLE = False
model_id = "phi-4-mini"

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max upload

# Store for field notebook entries
NOTEBOOK_DIR = Path("field_notes")
NOTEBOOK_DIR.mkdir(exist_ok=True)

# Temporary upload directory
UPLOAD_DIR = Path(tempfile.gettempdir()) / "on_device_ai_uploads"
UPLOAD_DIR.mkdir(exist_ok=True)

# Allowed file extensions
ALLOWED_EXTENSIONS = {'pdf', 'docx', 'xlsx', 'xls', 'txt', 'csv', 'doc'}

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def extract_text_from_pdf(filepath):
    """Extract text from PDF file"""
    if not PDF_AVAILABLE:
        return "[Error: PDF support not available. Install PyMuPDF or pypdf]"
    
    try:
        if PDF_BACKEND == "pymupdf":
            doc = fitz.open(filepath)
            text = ""
            for page_num, page in enumerate(doc, 1):
                text += f"\n--- Page {page_num} ---\n"
                text += page.get_text()
            doc.close()
            return text.strip()
        else:
            reader = PdfReader(filepath)
            text = ""
            for page_num, page in enumerate(reader.pages, 1):
                text += f"\n--- Page {page_num} ---\n"
                text += (page.extract_text() or "")
            return text.strip()
    except Exception as e:
        return f"[Error extracting PDF: {e}]"


def extract_text_from_docx(filepath):
    """Extract text from DOCX file"""
    if not DOCX_AVAILABLE:
        return "[Error: DOCX support not available. Install python-docx: pip install python-docx]"
    
    try:
        doc = DocxDocument(filepath)
        paragraphs = [para.text for para in doc.paragraphs if para.text.strip()]
        
        # Also extract tables
        tables_text = []
        for table in doc.tables:
            for row in table.rows:
                row_text = " | ".join(cell.text.strip() for cell in row.cells)
                if row_text.strip():
                    tables_text.append(row_text)
        
        full_text = "\n".join(paragraphs)
        if tables_text:
            full_text += "\n\n--- Tables ---\n" + "\n".join(tables_text)
        
        return full_text.strip()
    except Exception as e:
        return f"[Error extracting DOCX: {e}]"


def extract_text_from_xls_old(filepath):
    """Extract text from old XLS (Excel 97-2003) format"""
    if not XLS_AVAILABLE:
        return "[Error: Old XLS format support not available. Install xlrd: pip install xlrd]"
    
    try:
        wb = xlrd.open_workbook(filepath)
        text_parts = []
        
        for sheet_name in wb.sheet_names():
            sheet = wb.sheet_by_name(sheet_name)
            text_parts.append(f"\n--- Sheet: {sheet_name} ---")
            
            rows = []
            for row_idx in range(min(sheet.nrows, 500)):  # Limit to 500 rows
                row_values = []
                for col_idx in range(sheet.ncols):
                    cell = sheet.cell(row_idx, col_idx)
                    row_values.append(str(cell.value) if cell.value else "")
                if any(v.strip() for v in row_values):
                    rows.append(" | ".join(row_values))
            
            text_parts.append("\n".join(rows))
        
        return "\n".join(text_parts).strip()
    except Exception as e:
        # Try COM fallback on Windows
        com_result = extract_text_via_excel_com(filepath)
        if com_result:
            return com_result
        return f"[Error extracting old XLS: {e}]"


def extract_text_from_xlsx(filepath):
    """Extract text from Excel file (auto-detects XLS vs XLSX format)"""
    # Detect actual format based on file content, not extension
    actual_format = detect_excel_format(filepath)
    
    if actual_format == 'xls':
        # Old binary XLS format - try xlrd first, then COM
        result = extract_text_from_xls_old(filepath)
        if not result.startswith("[Error"):
            return result
        # Try COM fallback
        com_result = extract_text_via_excel_com(filepath)
        if com_result:
            return com_result
        return result
    elif actual_format == 'xlsx' or actual_format == 'unknown':
        # New XLSX format (or try it anyway)
        if not XLSX_AVAILABLE:
            # Try COM directly on Windows
            com_result = extract_text_via_excel_com(filepath)
            if com_result:
                return com_result
            return "[Error: Excel support not available. Install openpyxl: pip install openpyxl]"
        
        try:
            wb = openpyxl.load_workbook(filepath, data_only=True)
            text_parts = []
            
            for sheet_name in wb.sheetnames:
                sheet = wb[sheet_name]
                text_parts.append(f"\n--- Sheet: {sheet_name} ---")
                
                rows = []
                for row in sheet.iter_rows(values_only=True):
                    row_values = [str(cell) if cell is not None else "" for cell in row]
                    if any(v.strip() for v in row_values):
                        rows.append(" | ".join(row_values))
                
                text_parts.append("\n".join(rows[:500]))  # Limit to 500 rows per sheet
            
            wb.close()
            return "\n".join(text_parts).strip()
        except Exception as e:
            # Try COM fallback on Windows
            com_result = extract_text_via_excel_com(filepath)
            if com_result:
                return com_result
            # If COM also fails, try xlrd as last resort
            if XLS_AVAILABLE:
                try:
                    return extract_text_from_xls_old(filepath)
                except:
                    pass
            return f"[Error extracting Excel: {e}]"
    else:
        # Unknown format - try COM
        com_result = extract_text_via_excel_com(filepath)
        if com_result:
            return com_result
        return f"[Error: Unrecognized Excel format]"


def extract_text_from_txt(filepath):
    """Extract text from plain text file"""
    try:
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            return f.read().strip()
    except Exception as e:
        return f"[Error reading text file: {e}]"


def extract_text_from_file(filepath, filename):
    """Extract text from uploaded file based on extension"""
    ext = filename.rsplit('.', 1)[1].lower() if '.' in filename else ''
    
    if ext == 'pdf':
        return extract_text_from_pdf(filepath)
    elif ext == 'docx':
        return extract_text_from_docx(filepath)
    elif ext in ('xlsx', 'xls'):
        return extract_text_from_xlsx(filepath)
    elif ext in ('txt', 'csv'):
        return extract_text_from_txt(filepath)
    elif ext == 'doc':
        return "[Error: Legacy .doc format not supported. Please convert to .docx]"
    else:
        return f"[Error: Unsupported file format: {ext}]"


def generate_response(messages, max_tokens=1024):
    """Generate AI response using NPU or mock for demo"""
    # Try to initialize NPU on first use
    npu_available = init_npu()
    
    if npu_available and _npu_state["client"]:
        # Serialize NPU requests - NPU can only handle one inference at a time
        with _inference_lock:
            try:
                response = _npu_state["client"].chat.completions.create(
                    model=_npu_state["model_id"],
                    messages=messages,
                    max_tokens=max_tokens,
                    temperature=0.7
                )
                return response.choices[0].message.content
            except Exception as e:
                error_msg = str(e)
                if "busy" in error_msg.lower():
                    return "[NPU Busy] The processor is handling another request. Please wait a moment and try again."
                if "prompt" in error_msg.lower() and "long" in error_msg.lower():
                    return "[Input too long] Please use a shorter document or query. The NPU has a 1024 token limit."
                return f"[NPU Error: {e}] Please ensure Foundry Local is running."
    else:
        # Mock response for demo when NPU not available
        return generate_mock_response(messages)


def generate_mock_response(messages):
    """Generate mock responses for demo purposes"""
    user_msg = messages[-1]["content"].lower() if messages else ""
    
    if "audit" in user_msg or "document" in user_msg or "analyze" in user_msg:
        return """## Document Analysis Results

**Document Type:** Financial Statement / Audit Report
**Risk Level:** Medium

### Key Findings:
1. **Revenue Recognition** - Identified timing differences in Q3 entries
2. **Expense Classification** - 3 items flagged for review
3. **Compliance Status** - Generally compliant with GAAP standards

### Recommended Actions:
- Review entries dated 2025-09-15 through 2025-09-30
- Verify supporting documentation for flagged expenses
- Schedule follow-up with finance team

*Analysis performed locally on NPU - No data transmitted to cloud*"""

    elif "tax" in user_msg or "regulation" in user_msg or "law" in user_msg:
        return """## Tax Reference Results

**Query Category:** Corporate Tax / Regulatory Compliance

### Relevant Provisions:
1. **Section 199A** - Qualified Business Income Deduction
   - Applicable to pass-through entities
   - 20% deduction subject to limitations

2. **Recent Updates:**
   - New guidance on digital services taxation (2025)
   - Updated transfer pricing documentation requirements

### Key Considerations:
- Filing deadline: 15th day of 4th month after fiscal year end
- Estimated payments required if liability exceeds $1,000

*Reference lookup performed entirely on-device*"""

    elif "field" in user_msg or "note" in user_msg or "observation" in user_msg:
        return """## Field Note Processed

Your observation has been recorded and analyzed:

### Extracted Insights:
- **Category:** Site Assessment
- **Priority:** Standard
- **Follow-up Required:** Yes

### Suggested Tags:
- #field-observation
- #client-site
- #documentation

### AI Summary:
The observation has been logged with timestamp and location data. 
Recommend syncing with project management system when connectivity is restored.

*Processed offline using on-device AI*"""

    else:
        return """## AI Assistant Response

I'm running locally on this device's NPU (Neural Processing Unit), which means:

✓ **Privacy** - Your data never leaves this device
✓ **Speed** - Low-latency inference without network dependency  
✓ **Availability** - Works offline, in secure facilities, anywhere

**How can I help you today?**
- Analyze documents and extract insights
- Look up tax regulations and compliance requirements
- Process field notes and observations
- Summarize meeting notes or reports

*Powered by on-device AI - Intel NPU with OpenVINO acceleration*"""


@app.route('/')
def index():
    """Main page with tabbed interface"""
    # Check NPU status for display
    npu_available = _npu_state["available"] if _npu_state["initialized"] else False
    return render_template('index.html', npu_available=npu_available)


@app.route('/api/status')
def status():
    """Return system status"""
    # Trigger lazy init on status check
    npu_available = init_npu()
    return jsonify({
        "npu_available": npu_available,
        "model": _npu_state["model_id"],
        "endpoint": _npu_state["endpoint"],
        "timestamp": datetime.now().isoformat(),
        "mode": "NPU Inference" if npu_available else "Demo Mode"
    })


@app.route('/api/upload-document', methods=['POST'])
def upload_document():
    """Upload and extract text from a document file"""
    if 'file' not in request.files:
        return jsonify({"error": "No file provided"}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No file selected"}), 400
    
    if not allowed_file(file.filename):
        return jsonify({"error": f"Unsupported file type. Allowed: {', '.join(ALLOWED_EXTENSIONS)}"}), 400
    
    try:
        # Save file temporarily
        filename = file.filename
        filepath = UPLOAD_DIR / filename
        file.save(str(filepath))
        
        # Extract text
        extracted_text = extract_text_from_file(str(filepath), filename)
        
        # Clean up temp file
        try:
            os.remove(filepath)
        except:
            pass
        
        return jsonify({
            "text": extracted_text,
            "filename": filename,
            "length": len(extracted_text),
            "timestamp": datetime.now().isoformat()
        })
    
    except Exception as e:
        return jsonify({"error": f"Error processing file: {str(e)}"}), 500


@app.route('/api/analyze-document', methods=['POST'])
def analyze_document():
    """Analyze uploaded document"""
    data = request.json
    document_text = data.get('text', '')
    analysis_type = data.get('type', 'general')
    
    # Truncate document to fit within NPU prompt limits
    doc_preview = document_text[:600] if len(document_text) > 600 else document_text
    
    prompts = {
        'audit': "Audit assistant: Find compliance issues, risks, and key findings. Be concise.",
        'financial': "Financial analyst: Extract metrics, trends, and anomalies. Be concise.",
        'legal': "Legal reviewer: Identify key terms, obligations, and issues. Be concise.",
        'general': "Document analyst: Summarize key points and insights. Be concise."
    }
    
    messages = [
        {"role": "system", "content": prompts.get(analysis_type, prompts['general'])},
        {"role": "user", "content": f"Analyze:\n{doc_preview}"}
    ]
    
    result = generate_response(messages, max_tokens=512)
    
    return jsonify({
        "analysis": result,
        "processed_on": "NPU" if _npu_state["available"] else "Demo Mode",
        "timestamp": datetime.now().isoformat(),
        "document_length": len(document_text)
    })


@app.route('/api/knowledge-query', methods=['POST'])
def knowledge_query():
    """Query the knowledge assistant"""
    data = request.json
    query = data.get('query', '')
    domain = data.get('domain', 'general')
    
    # Truncate query to fit within NPU prompt limits
    query_truncated = query[:400] if len(query) > 400 else query
    
    domain_contexts = {
        'tax': "Tax law expert. Provide accurate tax regulation guidance.",
        'audit': "Audit standards expert. Provide audit procedure guidance.",
        'consulting': "Management consultant. Provide business frameworks and best practices.",
        'general': "Business assistant. Provide helpful professional information."
    }
    
    messages = [
        {"role": "system", "content": domain_contexts.get(domain, domain_contexts['general'])},
        {"role": "user", "content": query_truncated}
    ]
    
    result = generate_response(messages, max_tokens=512)
    
    return jsonify({
        "response": result,
        "domain": domain,
        "processed_on": "NPU" if _npu_state["available"] else "Demo Mode",
        "timestamp": datetime.now().isoformat()
    })


@app.route('/api/field-note', methods=['POST'])
def save_field_note():
    """Save and process a field note"""
    data = request.json
    note_text = data.get('text', '')
    location = data.get('location', 'Unknown')
    tags = data.get('tags', [])
    
    # Truncate to fit NPU limits
    note_truncated = note_text[:400] if len(note_text) > 400 else note_text
    
    # Generate AI summary
    messages = [
        {"role": "system", "content": "Field note assistant. Summarize observation, extract key points, suggest actions."},
        {"role": "user", "content": f"Location: {location}\nNote: {note_truncated}"}
    ]
    
    ai_summary = generate_response(messages, max_tokens=256)
    
    # Save note to local storage
    note_id = datetime.now().strftime("%Y%m%d_%H%M%S")
    note_file = NOTEBOOK_DIR / f"note_{note_id}.json"
    
    note_data = {
        "id": note_id,
        "text": note_text,
        "location": location,
        "tags": tags,
        "ai_summary": ai_summary,
        "timestamp": datetime.now().isoformat(),
        "synced": False
    }
    
    with open(note_file, 'w') as f:
        json.dump(note_data, f, indent=2)
    
    return jsonify({
        "status": "saved",
        "note_id": note_id,
        "ai_summary": ai_summary,
        "processed_on": "NPU" if _npu_state["available"] else "Demo Mode"
    })


@app.route('/api/field-notes')
def list_field_notes():
    """List all field notes"""
    notes = []
    for note_file in NOTEBOOK_DIR.glob("note_*.json"):
        with open(note_file) as f:
            notes.append(json.load(f))
    
    notes.sort(key=lambda x: x['timestamp'], reverse=True)
    return jsonify({"notes": notes})


@app.route('/api/chat', methods=['POST'])
def chat():
    """General chat endpoint"""
    data = request.json
    message = data.get('message', '')
    context = data.get('context', 'general')
    
    # Truncate to fit NPU limits
    message_truncated = message[:500] if len(message) > 500 else message
    
    messages = [
        {"role": "system", "content": "Helpful AI assistant on NPU. Be concise."},
        {"role": "user", "content": message_truncated}
    ]
    
    result = generate_response(messages, max_tokens=512)
    
    return jsonify({
        "response": result,
        "processed_on": "NPU" if _npu_state["available"] else "Demo Mode",
        "timestamp": datetime.now().isoformat()
    })


@app.route('/api/transcribe-audio', methods=['POST'])
def transcribe_audio():
    """Transcribe uploaded audio file - demo mode for on-device showcase"""
    if 'audio' not in request.files:
        return jsonify({"error": "No audio file provided"}), 400
    
    audio_file = request.files['audio']
    if audio_file.filename == '':
        return jsonify({"error": "No audio file selected"}), 400
    
    # Get file info for demo
    filename = audio_file.filename.lower()
    file_size = 0
    try:
        audio_file.seek(0, 2)  # Seek to end
        file_size = audio_file.tell()
        audio_file.seek(0)  # Reset to beginning
    except:
        pass
    
    # Demo transcriptions based on filename patterns or random selection
    demo_transcriptions = [
        "Observed potential control deficiency in the accounts receivable aging process. The client appears to be using outdated reconciliation procedures that don't align with current best practices. Recommend follow-up testing of sample transactions.",
        "Site visit to the warehouse facility completed. Inventory counts appear consistent with records. Noted some minor discrepancies in the raw materials section that require further investigation.",
        "Meeting with CFO completed. Discussed revenue recognition policies and related party transactions. Client confirmed no material changes to accounting policies this fiscal year.",
        "Reviewed fixed asset additions for the quarter. Several items exceeding capitalization threshold were properly documented. One item requires additional supporting documentation.",
        "Walkthrough of the procurement process completed. Internal controls appear to be operating effectively. Segregation of duties is maintained between requisition and approval functions.",
    ]
    
    import random
    
    # Select transcription based on filename hint or random
    if 'inventory' in filename or 'warehouse' in filename:
        transcription = demo_transcriptions[1]
    elif 'meeting' in filename or 'cfo' in filename:
        transcription = demo_transcriptions[2]
    elif 'asset' in filename or 'fixed' in filename:
        transcription = demo_transcriptions[3]
    elif 'procurement' in filename or 'control' in filename:
        transcription = demo_transcriptions[4]
    else:
        transcription = random.choice(demo_transcriptions)
    
    return jsonify({
        "transcription": transcription,
        "filename": audio_file.filename,
        "file_size_kb": round(file_size / 1024, 1) if file_size > 0 else "unknown",
        "processed_on": "On-Device (Demo Mode)",
        "note": "Demo transcription - replace with Whisper/faster-whisper for production",
        "timestamp": datetime.now().isoformat()
    })


@app.route('/api/hybrid-tax-audit', methods=['POST'])
def hybrid_tax_audit():
    """Hybrid AI Pipeline: NPU extraction + Azure analysis (simulated)
    
    This demonstrates the value proposition:
    1. NPU extracts and processes sensitive PII locally
    2. Only anonymized/aggregated data would be sent to Azure
    3. Azure provides advanced analysis capabilities
    """
    data = request.json
    document_text = data.get('text', '')
    filename = data.get('filename', 'unknown')
    
    # Truncate document to fit within NPU prompt limits (1024 token limit)
    # Keep it short for the demo - real implementation would chunk or summarize
    doc_preview = document_text[:600] if len(document_text) > 600 else document_text
    
    # For demo, we use the local NPU with a concise tax audit prompt
    system_prompt = "You are a tax auditor AI. Analyze the document and identify: 1) Key findings 2) Compliance issues 3) Risk flags. Be concise."

    user_prompt = f"""Tax audit analysis for: {filename}

Document excerpt:
{doc_preview}

List key findings, compliance concerns, and risk items."""

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt}
    ]
    
    analysis = generate_response(messages, max_tokens=512)
    
    return jsonify({
        "analysis": analysis,
        "pipeline": "Hybrid (NPU + Azure)",
        "local_processing": "PII extraction, anonymization",
        "cloud_processing": "Advanced tax analysis",
        "processed_on": "NPU" if _npu_state["available"] else "Demo Mode",
        "timestamp": datetime.now().isoformat()
    })


if __name__ == '__main__':
    print("\n" + "="*60)
    print("  ON-DEVICE AI DEMO")
    print("  Copilot+ PC with NPU Acceleration")
    print("="*60)
    print("  NPU Status: Will initialize on first request")
    print(f"  Model: {_npu_state['model_id']}")
    print("  URL: http://localhost:5000")
    print("="*60 + "\n")

    # Start PC performance monitor sidebar (F9 to toggle)
    if pc_monitor:
        try:
            url = pc_monitor.start()
            print(f"  PC Monitor: {url} (F9 to toggle sidebar)")
        except Exception as e:
            print(f"  PC Monitor: skipped ({e})")

    app.run(host='127.0.0.1', port=5000, debug=True)
