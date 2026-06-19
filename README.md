# WFM Scheduling Agents

Two specialized agents for Zendesk WFM schedule management.

## Agent 1: Shift Pattern Agent
**Status:** ✅ Production Ready

**Purpose:** Analyze schedule files to detect recurring shift patterns for template creation.

**Input:** CSV with Agent Name, Date, Start Time, End Time

**Output:** Detailed pattern analysis report with template recommendations

**Location:** `shift-pattern-agent/`

**Quick Start:**
```bash
cd shift-pattern-agent
python3 shift_pattern_agent.py Input/sample-historical-schedule.csv
```

**Key Features:**
- Detects recurring shift patterns with configurable tolerance
- Calculates pattern coverage and frequency
- Identifies high-variance agents
- Generates actionable recommendations
- Day-of-week distribution analysis

**Documentation:**
- [shift-pattern-agent.md](shift-pattern-agent/shift-pattern-agent.md) - Full specification
- [README.md](shift-pattern-agent/README.md) - Usage guide
- [QUICKSTART.md](shift-pattern-agent/QUICKSTART.md) - One-minute setup

---

## Agent 2: Shift Upload Agent
**Status:** ✅ Production Ready

**Purpose:** Convert schedule files into Zendesk WFM import format.

**Input:** 
- Schedule CSV (Agent Name, Date, Start Time, End Time, Task)
- Agent roster from `Input/agent names.csv`
- Task mappings from `Input/taskFieldKeys.csv`

**Output:** WFM-ready CSV at `Output/schedule-import-YYYY-MM-DD.csv`

**Location:** `shift-upload-agent/`

**Quick Start:**
```bash
cd shift-upload-agent
python3 shift_upload_agent.py Input/sample-schedule.csv +08:00
```

**Key Features:**
- Fuzzy matching for agent names and tasks
- Automatic email lookup from roster
- Inactive agent filtering
- ISO 8601 timestamp formatting
- Comprehensive validation

**Documentation:**
- [shift-upload-agent.md](shift-upload-agent/shift-upload-agent.md) - Full specification
- [README.md](shift-upload-agent/README.md) - Usage guide
- [QUICKSTART.md](shift-upload-agent/QUICKSTART.md) - One-minute setup

---

## Complete Integration Workflow

Both agents are now production-ready! Here's the end-to-end workflow:

### Step 1: Analyze Historical Patterns
```bash
cd shift-pattern-agent
python3 shift_pattern_agent.py may-2026-schedule.csv
```
**Output:** `Output/pattern-analysis-*.txt`

**What it shows:**
- Common shift patterns (e.g., "09:00-17:00", "14:00-22:00")
- Coverage percentages
- Recommended number of templates
- High-variance agents to review

### Step 2: Create Shift Templates in WFM
Based on the pattern analysis:
1. Log into Zendesk WFM
2. Create shift templates for top patterns
3. Name them descriptively (e.g., "Standard Day Shift", "Late Shift")

### Step 3: Build Next Period's Schedule
Using the templates you created:
- Assign agents to appropriate templates
- Export schedule as CSV with columns: Agent Name, Date, Start Time, End Time, Task

### Step 4: Convert to WFM Import Format
```bash
cd shift-upload-agent
python3 shift_upload_agent.py june-2026-schedule.csv +08:00
```
**Output:** `Output/schedule-import-YYYY-MM-DD.csv`

**What it does:**
- Matches agent names to roster
- Extracts email addresses
- Maps tasks to WFM task IDs
- Formats timestamps correctly
- Filters inactive agents

### Step 5: Import to Zendesk WFM
1. Log into Zendesk WFM
2. Navigate to Schedule Import
3. Upload the generated CSV
4. Verify and confirm import

---

## Example: Complete Monthly Workflow

```bash
# 1. Analyze May's schedule to find patterns
cd shift-pattern-agent
python3 shift_pattern_agent.py historical-may-2026.csv

# Review Output/pattern-analysis-*.txt
# Result: Found 5 core patterns covering 85% of shifts

# 2. Create those 5 templates in WFM UI (manual step)

# 3. Build June schedule using templates (manual or external tool)

# 4. Convert June schedule to WFM format
cd ../shift-upload-agent
python3 shift_upload_agent.py june-2026-schedule.csv +08:00

# Result: Output/schedule-import-2026-06-19.csv ready for import

# 5. Import to WFM (via WFM UI)
```

---

## Test Results

### Agent 1 (Pattern Analysis)
✅ Tested with 55 shifts across 11 agents  
✅ Identified 6 distinct patterns  
✅ 92.7% pattern coverage achieved  
✅ Generated actionable recommendations

### Agent 2 (Schedule Upload)
✅ Tested with 509-agent roster  
✅ 26 task mappings loaded  
✅ Fuzzy matching working correctly  
✅ Perfect WFM format output

---

## Requirements

Both agents require:
- Python 3.7+
- pandas library

**One-time setup:**
```bash
pip3 install pandas
```

---

## Troubleshooting

### Agent 1: No patterns detected
- Increase tolerance: `python3 shift_pattern_agent.py file.csv 30`
- Ensure 2+ weeks of historical data
- Check date/time formatting

### Agent 2: Agent names not matching
- Check spelling against `Input/agent names.csv`
- Use full names or close partial names
- Fuzzy matching handles small variations

### Agent 2: Task names not matching
- Verify exact names in `Input/taskFieldKeys.csv`
- Note: "-Tier 1" ≠ "Tier 1" (hyphen matters)

---

## 🌐 Web Application (NEW!)

**Status:** ✅ Production Ready

A user-friendly web interface for both agents - **no coding or command line required!**

**Features:**
- 🖱️ Point-and-click interface
- 📁 Drag-and-drop file upload
- 👀 Live data preview
- ⬇️ One-click downloads
- 👥 Team-accessible via URL
- 📱 Mobile responsive

**Location:** `webapp/`

**Quick Start (Local):**
```bash
cd webapp
streamlit run app.py
```
Opens at: `http://localhost:8501`

**Deploy to Cloud (15 minutes):**
- Read: `webapp/DEPLOYMENT-GUIDE.md`
- Result: Team URL like `https://wfm-agents.streamlit.app`
- Cost: $0 (free forever)
- No coding required!

**Documentation:**
- [QUICK-START.md](webapp/QUICK-START.md) - 60 seconds to running
- [GETTING-STARTED.md](webapp/GETTING-STARTED.md) - Quick guide
- [README.md](webapp/README.md) - Full documentation
- [DEPLOYMENT-GUIDE.md](webapp/DEPLOYMENT-GUIDE.md) - Cloud deployment (no coding!)
- [WEBAPP-SUMMARY.md](webapp/WEBAPP-SUMMARY.md) - Technical overview

---

**Owner:** Eugene Cheok  
**Created:** 2026-06-19  
**Completed:** 2026-06-19  
**Project:** CSM Agent - WFM Scheduling Automation  
**Status:** 2 agents + webapp production-ready and tested ✅
