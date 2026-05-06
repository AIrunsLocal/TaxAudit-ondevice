# Setup Guide — Snapdragon QNN NPU

> Complete instructions for running this demo on a Qualcomm Snapdragon-powered Copilot+ PC.

---

## Hardware Requirements

| Requirement | Details |
|-------------|---------|
| **Processor** | Qualcomm Snapdragon X Elite or Snapdragon X Plus |
| **NPU** | Qualcomm Hexagon NPU (45+ TOPS) |
| **RAM** | 16 GB minimum (32 GB recommended) |
| **Disk** | ~5 GB free (app + model download) |
| **OS** | Windows 11 (ARM64) |

### Verified Devices

- Surface Pro (11th Edition) with Snapdragon X Elite
- Surface Laptop (7th Edition) with Snapdragon X Elite/Plus
- Lenovo ThinkPad T14s Gen 6 (Snapdragon)
- Dell Inspiron 14 (Snapdragon)
- Any Copilot+ PC with Qualcomm Snapdragon X series

---

## Prerequisites

### 1. Python 3.10+ (ARM64)

Download the **ARM64** installer from [python.org](https://www.python.org/downloads/).

Verify after install:
```powershell
python --version
# Should show Python 3.10+ 
python -c "import platform; print(platform.machine())"
# Should show ARM64
```

### 2. Foundry Local Runtime

```powershell
winget install Microsoft.FoundryLocal
```

Verify:
```powershell
foundry --version
```

### 3. Phi-3.5 Mini QNN Model

The model downloads automatically on first run, but you can pre-download it:
```powershell
foundry model download phi-3.5-mini
```

Verify the QNN NPU variant is available:
```powershell
foundry model list | findstr phi-3.5
```

Expected output:
```
phi-3.5-mini    NPU    chat    2.78 GB    MIT
    phi-3.5-mini-instruct-qnn-npu:1
```

> **Important:** The model alias `phi-3.5-mini` automatically resolves to the QNN NPU variant on Snapdragon hardware. No extra configuration needed.

---

## Installation

### Option A: Quick Start (Recommended)

```powershell
# 1. Extract the zip and navigate to the folder
cd "Zava-AI-Runs-Local-Demo-QNN"

# 2. Run the setup script
.\setup.ps1

# 3. Start the app
python app.py

# 4. Open browser to http://localhost:5000
```

### Option B: Manual Setup

```powershell
# 1. Install Python dependencies
pip install -r requirements.txt

# 2. If pypdf fails (unlikely), install individually:
pip install flask openai foundry-local-sdk pypdf python-docx openpyxl xlrd

# 3. Start the application
python app.py
```

### Option C: Double-Click

Just double-click `START.bat` — it handles everything automatically.

---

## Python Package Notes for ARM64

Most dependencies are pure Python and work out of the box on ARM64. Key notes:

| Package | ARM64 Status | Notes |
|---------|-------------|-------|
| `flask` | ✅ Works | Pure Python |
| `openai` | ✅ Works | Pure Python |
| `foundry-local-sdk` | ✅ Works | Pure Python |
| `pypdf` | ✅ Works | Pure Python (replaces PyMuPDF which requires native compilation) |
| `python-docx` | ✅ Works | Pure Python |
| `openpyxl` | ✅ Works | Pure Python |
| `xlrd` | ✅ Works | Pure Python |
| `pywin32` | ✅ Works | Has ARM64 wheels |

> **Note:** This project uses `pypdf` instead of `PyMuPDF` for PDF parsing because PyMuPDF requires native C compilation and does not ship pre-built ARM64 Windows wheels.

---

## Verifying NPU Inference

After starting the app, confirm the NPU is active:

```powershell
# Check status endpoint
Invoke-RestMethod -Uri "http://127.0.0.1:5000/api/status" | ConvertTo-Json
```

Expected response:
```json
{
  "npu_available": true,
  "model": "phi-3.5-mini-instruct-qnn-npu:1",
  "mode": "NPU Inference",
  "endpoint": "http://127.0.0.1:XXXXX/v1"
}
```

Key indicators:
- `npu_available` = `true`
- `model` contains `qnn-npu` (not `generic-cpu`)
- `mode` = `NPU Inference` (not `Demo Mode`)

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| **"Demo Mode" instead of NPU** | Ensure Foundry Local is installed: `winget install Microsoft.FoundryLocal` |
| **Model not found** | Run `foundry model download phi-3.5-mini` to pre-download |
| **Model runs on CPU instead of NPU** | Check NPU drivers are up to date via Windows Update. Ensure `phi-3.5-mini-instruct-qnn-npu` variant appears in `foundry model list` |
| **pip install fails for a package** | All required packages are pure Python — try `python -m pip install --upgrade pip` then retry |
| **PyMuPDF error** | This project uses `pypdf`, not PyMuPDF. Run `pip install pypdf` |
| **"foundry" command not found** | Close and reopen PowerShell after installing Foundry Local to refresh PATH |
| **App won't start** | Check Python is ARM64: `python -c "import platform; print(platform.machine())"` should show `ARM64` |
| **Slow first response** | First inference loads the model onto the NPU (~5-10 seconds). Subsequent responses are fast |

---

## Architecture

```
User Browser (localhost:5000)
        │
        ▼
   Flask App (app.py)
        │
        ▼
  Foundry Local SDK
        │
        ▼
  Foundry Local Runtime ──► Qualcomm QNN Runtime
        │                          │
        ▼                          ▼
  Phi-3.5 Mini Model ◄──── Snapdragon Hexagon NPU
  (phi-3.5-mini-instruct-qnn-npu)
```

All inference runs locally on the Snapdragon NPU. Zero cloud calls. Zero data leaves the device.

---

## API Endpoints

| Endpoint | Method | Description | Uses NPU |
|----------|--------|-------------|----------|
| `/api/status` | GET | System status and model info | No |
| `/api/chat` | POST | General chat | Yes |
| `/api/upload-document` | POST | Upload & extract text from PDF/DOCX/XLSX | No |
| `/api/analyze-document` | POST | AI document analysis | Yes |
| `/api/knowledge-query` | POST | Domain knowledge queries | Yes |
| `/api/field-note` | POST | Save & AI-summarize field notes | Yes |
| `/api/field-notes` | GET | List saved field notes | No |
| `/api/hybrid-tax-audit` | POST | Tax audit analysis pipeline | Yes |
| `/api/transcribe-audio` | POST | Audio transcription (demo mode) | No |

---

*Last updated: April 6, 2026*
