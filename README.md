# On-Device AI Demo | Surface Copilot+ PC

> **⚠️ PROTOTYPE - This is a demo / proof of concept / reference implementation.**

A multi-tab Flask application demonstrating on-device AI capabilities using NPU acceleration on Surface Copilot+ PCs. Built following the [Vibe Coding for the NPU](https://techcommunity.microsoft.com/blog/surfaceitpro/vibe-coding-for-the-npu/4497674) workflow.

![DEMO](https://img.shields.io/badge/DEMO-Prototype-yellow)
![NPU](https://img.shields.io/badge/Surface-NPU%20Accelerated-blue)
![Offline](https://img.shields.io/badge/Works-Offline-green)

---

## Supported Platforms

| Platform | NPU Runtime | Model |
|----------|-------------|-------|
| **x64 (Intel)** | OpenVINO | Phi-4 Mini |
| **Arm64 (Snapdragon)** | QNN | Phi-3.5 Mini / Phi-4 Mini |

The app auto-detects your architecture and uses the appropriate PDF library (PyMuPDF on x64, pypdf on Arm64). See [SETUP_GUIDE_SNAPDRAGON.md](SETUP_GUIDE_SNAPDRAGON.md) for Arm64-specific setup notes.

---

## 🚀 How to Run This App

### Prerequisites

1. **Surface Copilot+ PC** with NPU (Neural Processing Unit)
2. **Windows 11** 
3. **Python 3.10+** installed
4. **Foundry Local** runtime installed

### Step-by-Step Instructions

```powershell
# Step 1: Install Foundry Local runtime (one-time setup)
winget install Microsoft.FoundryLocal

# Step 2: Navigate to the project folder
cd on-device-ai-demo

# Step 3: Install Python dependencies
pip install -r requirements.txt

# Step 4: Start the application
python app.py

# Step 5: Open your browser to:
# http://localhost:5000
```

### First Run Note
The **first run downloads the Phi-4 Mini model (~3GB)**. This takes a few minutes. Subsequent starts are instant.

### Quick Start Script
You can also use the included setup script:
```powershell
.\setup.ps1    # Install dependencies
python app.py  # Run the app
```

---

## 🎯 Features

| Tab | Description | Key Value |
|-----|-------------|-----------|
| **Overview** | Dashboard with stats and capabilities | Shows $0 cloud cost, 0ms latency |
| **Document Analysis** | Analyze PDFs, DOCX, XLSX on-device | Client data never leaves device |
| **Secure Tax Audit** | Hybrid AI: NPU anonymizes PII, Azure analyzes | Best of both worlds |
| **Knowledge Assistant** | Query regulations & standards offline | Works without internet |
| **Field Notes** | Voice input + AI processing | Mobile field work ready |

---

## 💡 Why On-Device AI?

- **🔒 Data Sovereignty**: Sensitive data NEVER leaves the device
- **✈️ Offline Ready**: Works on airplanes, secure facilities, anywhere
- **💰 Zero Cost**: No per-inference API fees after hardware
- **⚡ Low Latency**: Instant responses, no network round-trips

---

## 📁 Project Structure

```
on-device-ai-demo/
├── app.py                 # Main Flask application
├── templates/
│   └── index.html         # UI (5 tabs)
├── sample_documents/      # Demo PDFs for testing
├── sample_audio/          # Demo audio files
├── field_notes/           # Saved field notes (local)
├── requirements.txt       # Python dependencies
├── setup.ps1              # Setup script
├── DEMO_SCRIPT.md         # Demo walkthrough guide
└── README.md              # This file
```

---

## 🎪 Demo Tips

1. **Start with Overview tab** - explain the value proposition
2. **Turn on Airplane Mode** - proves true offline capability
3. **Use sample_documents/** - pre-loaded PDFs with realistic data
4. **Try Secure Tax Audit** - shows hybrid NPU + Azure approach
5. **Emphasize data sovereignty** - "This data never left your device"

---

## 🔧 Technical Stack

| Component | Technology |
|-----------|------------|
| Web Framework | Flask |
| AI Runtime | Foundry Local |
| Model | Phi-4 Mini / Phi-3.5 Mini |
| Hardware | Surface NPU (Intel OpenVINO or Qualcomm QNN) |
| API Format | OpenAI-compatible |

---

## 🔗 References

- [Vibe Coding for the NPU](https://techcommunity.microsoft.com/blog/surfaceitpro/vibe-coding-for-the-npu/4497674)
- [Foundry Local Documentation](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/)
- [Surface Copilot+ PCs](https://www.microsoft.com/en-us/surface)

---

## ⚠️ Disclaimers

- **This is a PROTOTYPE / demo / reference implementation**
- Foundry Local is in preview - not for production use
- AI responses should always be verified by humans
- Test on target hardware before any deployment

---

*Built for demonstrating on-device AI capabilities on Surface Copilot+ PCs*
