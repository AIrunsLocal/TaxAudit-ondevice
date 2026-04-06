# Deloitte On-Device AI Demo Script

> **Estimated Duration:** 15-20 minutes  
> **Target Audience:** Deloitte Partners, IT Leadership, Client Engagement Teams

---

## Pre-Demo Setup (2 minutes before)

1. **Start the demo server:**
   ```powershell
   cd C:\Users\rohenr\Documents\on-device-ai-demo
   python app.py
   ```

2. **Open browser to:** http://localhost:5000

3. **Verify NPU status** in header shows "NPU Active" (green dot)

4. **Have sample documents ready:**
   - `sample_documents/Tax_Return_Acme_Corp_FY2025.pdf`
   - `sample_documents/Sample_Audit_Report.pdf`

5. **Optional:** Disconnect from internet to demonstrate offline mode

---

## Opening (1 minute)

### Talking Points:

> "Today I want to show you something that addresses one of our biggest challenges in professional services: **How do we leverage AI while protecting client confidentiality?**"

> "This demo showcases **on-device AI processing** running on a Surface Copilot+ PC with NPU. The key insight? **Sensitive client data never leaves the device.**"

Point to the header indicators:
- **PROTOTYPE badge** - This is a proof-of-concept
- **NPU Active** - Neural Processing Unit is running
- **Online/Offline indicator** - Works without internet

---

## Demo Flow

### Tab 1: Overview (1 minute)

**Navigate to:** Overview tab (default)

**Highlight the four stat cards:**

| Stat | Talking Point |
|------|---------------|
| **0ms Network Latency** | "No round trips to the cloud. Instant responses." |
| **$0.00 Cloud Costs** | "After hardware purchase, no per-inference costs. Think about the economics at scale." |
| **100% Data On-Device** | "This is the headline. Client PII, financials, PHI - it stays right here." |
| **Works Offline** | "Imagine using this in a secure client facility with no internet access." |

**Key Features to mention:**
- Document Analysis for audit reports
- Knowledge base for standards lookup
- Voice-enabled field notes

---

### Tab 2: Document Analysis (3 minutes)

**Navigate to:** Document Analysis tab

**Demo Steps:**

1. **Upload a sample document:**
   - Click the upload area
   - Select `Sample_Audit_Report.pdf` from sample_documents folder
   - *Or* drag and drop the file

2. **Select Analysis Type:** "Audit Report"

3. **Click "Analyze Document"**

4. **While processing, explain:**
   > "Notice what's happening here. The document is being parsed entirely on this device. The NPU - that's the Neural Processing Unit - is running inference using a Phi-4 model. No data is being sent anywhere."

5. **Review results:**
   - Point out the structured analysis
   - Highlight key findings extracted
   - Show the "Processed on NPU" indicator

6. **Export to PDF:**
   - Click "Export PDF" button
   - Show the Deloitte-branded output
   > "Partners can generate deliverables right from the field."

---

### Tab 3: Secure Tax Audit (5 minutes) ⭐ KEY DEMO

**Navigate to:** Secure Tax Audit tab

**This is the most important part of the demo - hybrid AI pipeline.**

**Setup the narrative:**
> "Here's where it gets interesting. Sometimes we need more powerful AI capabilities than what fits on a device. But we can't send client tax returns to the cloud. This hybrid approach solves that."

**Point to the pipeline diagram:**

```
Upload → NPU Extract → Anonymize → Azure AI → Results
         (LOCAL)      (LOCAL)     (CLOUD)
```

> "Steps 2 and 3 happen entirely on your device. The NPU identifies and removes all PII before anything goes to Azure."

**Demo Steps:**

1. **Upload tax document:**
   - Select `Tax_Return_Acme_Corp_FY2025.pdf`
   > "This contains fake but realistic PII - SSNs, EINs, names, addresses."

2. **Click "Run Secure Tax Audit"**

3. **Watch the console visualization:**
   - Real-time NPU processing output
   - PII detection highlights
   - Anonymization in progress

4. **Toggle between Original and Anonymized views:**
   - **Original:** Red border, shows SSNs, names highlighted
   - **Anonymized:** Green border, shows [REDACTED-SSN], [PERSON] etc.
   
   > "Look at this side-by-side. On the left, the actual client data. On the right, what gets sent to Azure. No SSNs. No names. No addresses. Just the financial structure."

5. **Review the value proposition banner:**
   - 100% PII stays on-device
   - 0 SSNs sent to cloud
   - Compliant with data residency

6. **Show Azure AI results:**
   - Advanced analysis from GPT-4
   - Based only on anonymized data
   
   > "We get the power of Azure AI without the risk. Best of both worlds."

7. **Export the report** for the engagement file

---

### Tab 4: Knowledge Assistant (2 minutes)

**Navigate to:** Knowledge Assistant tab

**Demo Steps:**

1. **Select domain:** "Tax Regulations"

2. **Enter query:** 
   > "What are the key documentation requirements for revenue recognition under ASC 606?"

3. **Click "Search Knowledge Base"**

4. **Explain while processing:**
   > "Imagine having instant access to audit standards, tax regulations, and firm methodologies - right on your laptop. No internet required. Perfect for client sites."

5. **Show results and export**

---

### Tab 5: Field Notes (3 minutes)

**Navigate to:** Field Notes tab

**Setup:**
> "Field notes are critical during engagements. But typing detailed observations is slow. Watch this."

**Demo Voice Input:**

1. **Click the microphone button** 🎤

2. **Speak clearly:**
   > "Observed potential control deficiency in accounts receivable. Client using outdated reconciliation procedures. Recommend follow-up testing of sample transactions from Q3."

3. **Show real-time transcription**
   > "That's using the browser's speech recognition. No cloud API. Completely local."

4. **Add location:** "Client HQ - Finance Dept"

5. **Add tags:** "AR, controls, follow-up"

6. **Click "Save & Process Note"**

7. **Review AI Summary:**
   - Auto-generated structure
   - Key points extracted
   - Suggested follow-up actions

8. **Show "Upload to Dynamics 365":**
   - Click the button
   - Watch the progress animation
   - Show the generated Record ID
   
   > "Now this note is in our engagement management system, ready for the review process."

9. **Export to PDF** for documentation

---

## Offline Mode Demo (Optional - 2 minutes)

**If you disconnected from internet earlier:**

1. Point to the **OFFLINE MODE** indicator (airplane icon, green)

2. **Repeat any of the tabs** - everything still works

> "This is the power of on-device AI. Secure facilities, airplanes, remote locations - your AI capabilities travel with you."

---

## Closing (1 minute)

### Key Takeaways:

1. **Client Confidentiality** - PII never leaves the device
2. **Economics at Scale** - No per-inference cloud costs
3. **Universal Availability** - Works offline, anywhere
4. **Hybrid Intelligence** - Local security + cloud power when needed
5. **Productivity Anywhere** - Voice notes, instant analysis, PDF exports

### Call to Action:

> "This is a prototype, but it demonstrates what's possible with Surface Copilot+ PCs and on-device AI. We're looking for pilot engagements to test this in real-world scenarios. Which of your teams might benefit from this?"

---

## Q&A Talking Points

| Question | Response |
|----------|----------|
| "What model is running?" | "Phi-4 Mini from Microsoft, optimized for NPU via OpenVINO" |
| "How much does it cost?" | "Zero after hardware. The NPU is built into Surface Copilot+ PCs. No cloud API fees." |
| "Is the data really local?" | "Yes. Run network monitor - zero traffic during processing. Demo offline if skeptical." |
| "What about model updates?" | "Foundry Local handles model management. Updates are cached locally." |
| "Can this handle larger documents?" | "Current prototype handles typical audit documents. Production would need optimization." |
| "What about accuracy?" | "This is augmentation, not replacement. Human review is always required." |

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| NPU shows "Demo Mode" | Restart app, ensure NPU drivers installed |
| Voice input not working | Use Chrome or Edge (Safari has issues) |
| Document upload fails | Check file format (.pdf, .docx, .xlsx supported) |
| Server not starting | Run `pip install -r requirements.txt` |

---

## Demo Resources

- **GitHub Repo:** https://github.com/rohenr_microsoft/on-device-ai-demo
- **Sample Documents:** `sample_documents/` folder
- **Sample Audio:** `sample_audio/` folder (90-second files)
- **NPU Blog Reference:** [Vibe Coding for the NPU](https://techcommunity.microsoft.com/blog/surfaceitpro/vibe-coding-for-the-npu/4497674)

---

*Last updated: April 3, 2026*
