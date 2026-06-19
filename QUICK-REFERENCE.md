# WFM Agents - Quick Reference Card

## 🚀 Getting Started (30 seconds)

```bash
# Install pandas (one-time only)
pip3 install pandas

# Test Agent 1
cd "/Users/eugenecheok/CSM Agent/Agents/shift-pattern-agent"
python3 shift_pattern_agent.py Input/sample-historical-schedule.csv

# Test Agent 2
cd "/Users/eugenecheok/CSM Agent/Agents/shift-upload-agent"
python3 shift_upload_agent.py Input/sample-schedule.csv +08:00
```

---

## 🔍 Agent 1: Shift Pattern Analyzer

**Purpose:** Find recurring shift patterns in historical data

**Command:**
```bash
python3 shift_pattern_agent.py <schedule.csv> [tolerance] [min_count]
```

**Input:** CSV with `Agent Name, Date, Start Time, End Time`

**Output:** `Output/pattern-analysis-*.txt`

**Examples:**
```bash
# Default (±15 min tolerance, 2+ occurrences)
python3 shift_pattern_agent.py may-schedule.csv

# Lenient (±30 min tolerance)
python3 shift_pattern_agent.py may-schedule.csv 30

# Strict (exact matches, 5+ occurrences)
python3 shift_pattern_agent.py may-schedule.csv 0 5
```

---

## 📤 Agent 2: Schedule Upload Converter

**Purpose:** Convert schedules to Zendesk WFM import format

**Command:**
```bash
python3 shift_upload_agent.py <schedule.csv> [timezone]
```

**Input:** CSV with `Agent Name, Date, Start Time, End Time, Task`

**Output:** `Output/schedule-import-*.csv`

**Examples:**
```bash
# APAC timezone
python3 shift_upload_agent.py june-schedule.csv +08:00

# UTC
python3 shift_upload_agent.py june-schedule.csv +00:00

# US Eastern
python3 shift_upload_agent.py june-schedule.csv -05:00
```

---

## 🔄 Complete Workflow

```bash
# 1. Analyze historical patterns
cd shift-pattern-agent
python3 shift_pattern_agent.py historical-may.csv

# 2. Review Output/pattern-analysis-*.txt

# 3. Create templates in Zendesk WFM (manual)

# 4. Build new schedule using templates (manual)

# 5. Convert to WFM import format
cd ../shift-upload-agent
python3 shift_upload_agent.py new-june-schedule.csv +08:00

# 6. Import Output/schedule-import-*.csv to WFM (manual)
```

---

## 📊 What Each Agent Shows

### Agent 1 Output
```
Template 1: "09:00-17:00"
  Duration:    8.0 hours
  Occurrences: 17 (30.9% of all shifts)
  Agents:      4
  
Pattern Coverage: 51/55 shifts (92.7%)

Recommendations:
  ✓ Create 5 core shift templates in Zendesk WFM
```

### Agent 2 Output
```
Loading reference data...
✓ Loaded 509 agents from roster
✓ Loaded 26 task mappings

PROCESSING COMPLETE
✓ Generated 145 schedule entries
✓ Saved to: Output/schedule-import-2026-06-23.csv

⚠ Excluded 3 inactive agents
🔍 Fuzzy matches applied (5):
  - Agent: 'Aaron' → 'Aaron Dutch'
```

---

## ⚠️ Common Issues

### "No module named 'pandas'"
```bash
pip3 install pandas
```

### "Could not map agent names"
- Check spelling in Input/agent names.csv
- Use full or partial names
- Fuzzy matching handles small variations

### "Could not map task names"
- Verify exact names in Input/taskFieldKeys.csv
- Note: "-Tier 1" ≠ "Tier 1"

### "No patterns detected"
```bash
# Try more lenient tolerance
python3 shift_pattern_agent.py file.csv 30
```

---

## 📁 File Locations

```
Agents/
├── shift-pattern-agent/
│   ├── shift_pattern_agent.py    ← Run this
│   ├── Input/                      ← Put schedules here
│   └── Output/                     ← Reports appear here
│
└── shift-upload-agent/
    ├── shift_upload_agent.py      ← Run this
    ├── Input/
    │   ├── agent names.csv         ← Agent roster (required)
    │   ├── taskFieldKeys.csv       ← Task IDs (required)
    │   └── [your-schedule.csv]     ← Put schedules here
    └── Output/                     ← WFM files appear here
```

---

## 🎯 Quick Decisions

### Which tolerance for Agent 1?
- **15 min** (default) - Most cases
- **30 min** - Variable schedules
- **0 min** - Exact patterns only

### Which timezone for Agent 2?
- **+08:00** - APAC/Singapore
- **+00:00** - UTC
- **+01:00** - Europe/CET
- **-05:00** - US Eastern

---

## 📚 More Help

- **Quick start:** Read `QUICKSTART.md` in each folder
- **Full guide:** Read `README.md` in each folder
- **Deep dive:** Read `[agent-name].md` in each folder
- **Overview:** Read main `README.md` in Agents/ folder

---

## ✅ Status

**Both agents:** Production Ready ✅  
**Last tested:** 2026-06-19  
**Test data:** ✅ Included
