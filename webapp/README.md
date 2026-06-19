# WFM Scheduling Agents - Web Application

A user-friendly web interface for the WFM Scheduling Agents. No coding required!

## ✨ Features

- 🖱️ **Point-and-click interface** - No command line needed
- 📁 **Drag-and-drop file upload** - Easy CSV uploads
- 🔍 **Pattern Analyzer** - Detect recurring shift patterns
- 📤 **Upload Converter** - Convert to WFM import format
- 👀 **Live preview** - See your data before processing
- ⬇️ **One-click download** - Get results instantly
- 👥 **Team-friendly** - Share URL with your team

## 🚀 Quick Start (Local Testing)

### 1. Install Streamlit (one-time only)
```bash
pip3 install streamlit
```

### 2. Run the webapp
```bash
cd "/Users/eugenecheok/CSM Agent/Agents/webapp"
streamlit run app.py
```

### 3. Open in browser
The app will automatically open at: `http://localhost:8501`

## 📱 Using the Web Interface

### Pattern Analyzer
1. Select "🔍 Pattern Analyzer"
2. Upload your schedule CSV (Agent Name, Date, Start Time, End Time)
3. Set tolerance (default: 15 minutes)
4. Set minimum pattern count (default: 2)
5. Click "🚀 Analyze Patterns"
6. Download the analysis report

### Upload Converter
1. Select "📤 Upload Converter"
2. Upload your schedule CSV (Agent Name, Date, Start Time, End Time, Task)
3. Select timezone (default: +08:00 Singapore)
4. Click "🚀 Convert Schedule"
5. Download the WFM import file

## 🌐 Deploy to Streamlit Cloud (For Team Access)

See [DEPLOYMENT-GUIDE.md](DEPLOYMENT-GUIDE.md) for step-by-step instructions.

**Result:** Your team can access the app at a URL like:
`https://wfm-agents.streamlit.app`

## 📊 What Your Team Will See

```
┌──────────────────────────────────────────────────┐
│  🚀 WFM Scheduling Agents                        │
├──────────────────────────────────────────────────┤
│                                                  │
│  [🔍 Pattern Analyzer] [📤 Upload Converter]    │
│                                                  │
│  📁 Upload Schedule File                         │
│  ┌────────────────────────────────────────┐    │
│  │  Drag and drop file here               │    │
│  │  or click to browse                    │    │
│  └────────────────────────────────────────┘    │
│                                                  │
│  ⚙️ Settings                                     │
│  Timezone: [+08:00 (Singapore/APAC) ▼]         │
│                                                  │
│  [🚀 Convert Schedule]                          │
│                                                  │
│  ✅ Conversion Complete!                        │
│  👀 Preview: 145 entries, 23 agents            │
│  [⬇️ Download WFM Import CSV]                   │
│                                                  │
└──────────────────────────────────────────────────┘
```

## 🛠 Features Explained

### Pattern Analyzer
- **Tolerance:** Allow ±N minutes variation when grouping shifts
  - 15 min: Groups 09:00-17:00 and 09:15-17:15
  - 30 min: More lenient grouping
  - 0 min: Exact matches only

- **Minimum Count:** Show patterns appearing N+ times
  - 2: All recurring patterns
  - 5: Only significant patterns

### Upload Converter
- **Timezone:** Formats timestamps for your region
  - +08:00: Singapore/APAC
  - +00:00: UTC
  - +01:00: Europe
  - -05:00: US Eastern

- **Auto-features:**
  - ✅ Fuzzy name matching
  - ✅ Email lookup from roster
  - ✅ Inactive agent filtering
  - ✅ Task ID mapping
  - ✅ Validation

## 📁 File Requirements

### Pattern Analyzer Input
```csv
Agent Name,Date,Start Time,End Time
Aaron Dutch,2026-06-01,09:00,17:00
```

### Upload Converter Input
```csv
Agent Name,Date,Start Time,End Time,Task
Aaron Dutch,2026-06-23,09:00,12:00,-Tier 2
```

### Upload Converter Reference Files
The webapp automatically loads:
- `shift-upload-agent/Input/agent names.csv` (509 agents)
- `shift-upload-agent/Input/taskFieldKeys.csv` (26 tasks)

**These files must be present!**

## ⚠️ Troubleshooting

### "Module not found" error
```bash
pip3 install -r requirements.txt
```

### "Cannot find agent names.csv"
Ensure reference files are in:
- `/shift-upload-agent/Input/agent names.csv`
- `/shift-upload-agent/Input/taskFieldKeys.csv`

### Port already in use
```bash
streamlit run app.py --server.port 8502
```

### Webapp won't start
Check Python version:
```bash
python3 --version  # Should be 3.7+
```

## 🎯 Team Workflow

### For Pattern Analysis:
1. Team member visits the webapp URL
2. Selects "Pattern Analyzer"
3. Uploads historical schedule CSV
4. Reviews detected patterns
5. Downloads analysis report
6. Creates templates in WFM based on findings

### For Schedule Upload:
1. Team member visits the webapp URL
2. Selects "Upload Converter"
3. Uploads new schedule CSV
4. Selects timezone
5. Downloads WFM import file
6. Imports file into Zendesk WFM

## 💡 Tips

- **Large files:** Web app supports files up to 200MB
- **Multiple files:** Process one at a time
- **Data preview:** Always check preview before processing
- **Save results:** Download immediately (not stored on server)
- **Browser:** Works on Chrome, Firefox, Safari, Edge

## 🆘 Getting Help

1. Click "ℹ️ Required Reference Files" in the webapp
2. Check error messages in "🔍 Technical Details"
3. Review documentation in main Agents/ folder
4. Check agent-specific READMEs for file format requirements

## 📦 Files Structure

```
webapp/
├── app.py                  # Main Streamlit app
├── requirements.txt        # Python dependencies
├── .streamlit/
│   └── config.toml        # Streamlit configuration
├── README.md              # This file
└── DEPLOYMENT-GUIDE.md    # Cloud deployment instructions
```

## ✅ Status

**Status:** ✅ Production Ready
**Last Updated:** 2026-06-19
**Python Version:** 3.7+
**Team Access:** Ready for Streamlit Cloud deployment
