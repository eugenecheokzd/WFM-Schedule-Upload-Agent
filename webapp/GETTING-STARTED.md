# Getting Started - WFM Scheduling Agents Webapp

**Welcome!** This guide will get you up and running in 2 minutes.

---

## 🚀 Option 1: Test Locally (Right Now!)

### Step 1: Install Streamlit (one-time only)
```bash
pip3 install streamlit
```

### Step 2: Start the webapp
**Easy way (double-click):**
- Find the file: `START-WEBAPP.sh`
- Double-click it
- Webapp opens in your browser automatically!

**Or via command line:**
```bash
cd "/Users/eugenecheok/CSM Agent/Agents/webapp"
streamlit run app.py
```

### Step 3: Use the webapp
1. Browser opens at: `http://localhost:8501`
2. Select an agent (Pattern Analyzer or Upload Converter)
3. Upload your CSV file
4. Click "Process"
5. Download results!

### Step 4: Stop the webapp
- Press `Ctrl+C` in the terminal
- Or close the terminal window

---

## 🌐 Option 2: Deploy for Your Team (15 minutes)

Follow the step-by-step guide in [DEPLOYMENT-GUIDE.md](DEPLOYMENT-GUIDE.md)

**What you'll get:**
- Public URL like: `https://wfm-agents.streamlit.app`
- Your team can access from anywhere
- No installation needed for them
- Free forever!

---

## 📚 What's Included?

### Files Created:
```
webapp/
├── app.py                      # Main webapp (400+ lines)
├── requirements.txt            # Dependencies
├── .streamlit/config.toml      # Configuration
├── START-WEBAPP.sh             # Quick launcher
├── README.md                   # Full documentation
├── DEPLOYMENT-GUIDE.md         # Deploy to cloud (no coding!)
└── GETTING-STARTED.md          # This file
```

### Features:
✅ **Pattern Analyzer**
- Upload historical schedules
- Detect recurring shift patterns
- View statistics and recommendations
- Download detailed report

✅ **Upload Converter**
- Upload schedule files
- Convert to WFM import format
- Select timezone
- Download WFM-ready CSV

✅ **User-Friendly**
- Drag-and-drop file upload
- Live data preview
- Clear error messages
- One-click downloads

---

## 🎯 Quick Test

### Test Pattern Analyzer:
1. Start webapp (see above)
2. Select "🔍 Pattern Analyzer"
3. Upload: `../shift-pattern-agent/Input/sample-historical-schedule.csv`
4. Click "🚀 Analyze Patterns"
5. You should see 6 patterns detected!

### Test Upload Converter:
1. Select "📤 Upload Converter"
2. Upload: `../shift-upload-agent/Input/sample-schedule.csv`
3. Timezone: `+08:00 (Singapore/APAC)`
4. Click "🚀 Convert Schedule"
5. You should see 12 entries ready for download!

---

## 📱 Using on Mobile/Tablet

The webapp is **responsive** and works on:
- ✅ Desktop (Chrome, Firefox, Safari, Edge)
- ✅ Tablet (iPad, Android tablets)
- ✅ Mobile (iPhone, Android phones)

**Note:** File upload on mobile works but desktop is recommended for best experience.

---

## 🎨 Interface Overview

```
┌────────────────────────────────────────────┐
│  🚀 WFM Scheduling Agents                  │  ← Title
├────────────────────────────────────────────┤
│  [🔍 Pattern Analyzer] [📤 Converter]     │  ← Agent selection
├────────────────────────────────────────────┤
│                                            │
│  📁 Upload Schedule File                   │
│  ┌──────────────────────────────────────┐ │
│  │  Drag and drop CSV here              │ │  ← File upload area
│  │  or click to browse                  │ │
│  └──────────────────────────────────────┘ │
│                                            │
│  👀 Preview Data (expandable)             │  ← See your data
│                                            │
│  ⚙️ Settings                               │
│    Timezone: [+08:00 Singapore ▼]        │  ← Configuration
│                                            │
│  [🚀 Process Schedule]                    │  ← Execute button
│                                            │
│  ✅ Processing Complete!                  │  ← Results
│  📊 Metrics: 145 entries, 23 agents       │
│  👀 Preview first 10 rows                 │
│  [⬇️ Download Results]                    │  ← Download
│                                            │
└────────────────────────────────────────────┘
```

### Sidebar (Left):
- 📖 About information
- 💡 Quick help
- 📝 Instructions

---

## ⚠️ Common Issues

### "Connection error" when starting
**Solution:** Port 8501 might be in use
```bash
streamlit run app.py --server.port 8502
```

### "Module not found: streamlit"
**Solution:** Install dependencies
```bash
pip3 install -r requirements.txt
```

### "Cannot find agent names.csv"
**Solution:** Make sure folder structure is intact:
```
Agents/
├── webapp/ ← You are here
├── shift-pattern-agent/
└── shift-upload-agent/
    └── Input/
        ├── agent names.csv     ← Must exist
        └── taskFieldKeys.csv   ← Must exist
```

### Webapp is slow
**Solution:** 
- Large CSV files take time to process (normal)
- Watch the spinner animation - it's working!
- For very large files (1000+ rows), consider splitting

---

## 🎓 Next Steps

### After Local Testing:
1. ✅ Test both agents with sample data
2. ✅ Test with your own CSV files
3. ✅ Verify downloaded results
4. ✅ Share with one teammate first
5. ✅ Deploy to Streamlit Cloud (see DEPLOYMENT-GUIDE.md)

### Going to Production:
1. Follow [DEPLOYMENT-GUIDE.md](DEPLOYMENT-GUIDE.md)
2. Get your public URL
3. Share with team
4. Monitor usage in Streamlit Cloud dashboard
5. Update as needed (auto-deploys on code changes)

---

## 💡 Tips

- **Bookmark the URL** for easy access
- **Keep reference files updated** in shift-upload-agent/Input/
- **Test with sample data** before using real schedules
- **Check preview** before processing
- **Download results immediately** (not stored on server)

---

## 🆘 Need Help?

1. **Check README.md** - Full documentation
2. **Check DEPLOYMENT-GUIDE.md** - Cloud deployment steps
3. **Error messages** - Click "🔍 Technical Details" in webapp
4. **Reference files** - Check agent-specific documentation:
   - `../shift-pattern-agent/README.md`
   - `../shift-upload-agent/README.md`

---

## ✅ Quick Checklist

Before sharing with your team:

- [ ] Tested locally on your machine
- [ ] Both agents work with sample data
- [ ] Tested with your own CSV files
- [ ] Downloaded results successfully
- [ ] Read DEPLOYMENT-GUIDE.md
- [ ] Deployed to Streamlit Cloud (or planned)
- [ ] Shared URL with one person (test user)
- [ ] Monitored for any issues
- [ ] Ready to share with full team!

---

**Status:** ✅ Ready to Use  
**Time to First Run:** 2 minutes  
**Deployment Time:** 15 minutes  
**Coding Required:** NONE!

**Let's get started! 🚀**
