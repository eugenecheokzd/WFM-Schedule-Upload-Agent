# Shift Pattern Agent

## Purpose

Analyze uploaded Google Sheets or Excel files containing agent schedules to identify recurring shift patterns. These patterns can then be converted into shift templates for Zendesk WFM scheduling.

## Input

**File Formats:** Google Sheets (exported as CSV/XLSX) or Excel (.xlsx, .xls)

**Expected Columns:**
- Agent Name
- Date
- Start Time
- End Time

**Schedule Periods:** Daily, weekly, or monthly schedules

**Format Notes:** No merged cells or complex formatting expected

## Processing Logic

### Pattern Detection
The agent will analyze the schedule data to:

1. **Group similar shifts** — Identify shifts with matching start/end times
2. **Calculate frequency** — Count how often each pattern occurs
3. **Detect consistency** — Flag agents with highly variable vs. consistent schedules
4. **Identify outliers** — Highlight one-off shifts that don't fit common patterns

### Questions to Resolve (Configuration)
- **Tolerance for variation:** Should 9:00-17:00 and 9:15-17:15 be grouped as the same template, or treated separately?
- **Day-of-week patterns:** Should the agent detect patterns like "all Mondays are 8-4, all Fridays are 10-6"?
- **Break handling:** Breaks not typically in source files — assume standard breaks based on shift length, or note as "not specified"?
- **Rotating patterns:** Should it detect multi-week rotation patterns (Week A: 9-5, Week B: 12-8)?

### Edge Cases
- One-off shifts (training, meetings)
- PTO / leave days
- Public holidays
- Partial shifts
- Agents with completely unique schedules

## Output

**Format Options:**
- JSON (for Zendesk WFM API import)
- CSV (for bulk upload)
- Markdown summary report with template definitions

**Output Structure (Draft):**

```
SHIFT PATTERN ANALYSIS
======================

Total Agents: 25
Total Shift Records: 450
Analysis Period: 2026-05-01 to 2026-05-31

DETECTED TEMPLATES
------------------

Template 1: "Standard Day Shift"
- Start: 09:00
- End: 17:00
- Duration: 8h 0m
- Occurrences: 180 (40% of all shifts)
- Agents using this template: 15

Template 2: "Early Shift"
- Start: 07:00
- End: 15:00
- Duration: 8h 0m
- Occurrences: 90 (20% of all shifts)
- Agents using this template: 8

Template 3: "Late Shift"
- Start: 13:00
- End: 21:00
- Duration: 8h 0m
- Occurrences: 85 (19% of all shifts)
- Agents using this template: 7

OUTLIERS
--------
- Agent: John Smith — 12 unique shift patterns (high variability)
- Agent: Sarah Lee — 1 shift (insufficient data)

RECOMMENDATIONS
---------------
- 3 core templates cover 79% of all shifts
- Consider consolidating Templates 4-7 (each <5% usage)
- Flag 3 agents with inconsistent schedules for review
```

**Zendesk WFM Integration:**
- TBD: Confirm required format for WFM shift template import
- TBD: API endpoints or manual entry process

## Implementation Notes

**Technology Stack:** TBD (Python script, Claude agent with file analysis tools, etc.)

**Dependencies:**
- File parsing (pandas, openpyxl for Excel)
- Date/time handling (datetime, dateutil)
- Pattern detection algorithms
- Output formatting

**Execution Mode:**
- On-demand CLI tool
- Upload interface (web form or Slack bot)
- Scheduled analysis of shared folder

## Example Files

See `examples/` folder for:
- Sample input schedule files
- Sample output reports
- Zendesk WFM template format reference

---

**Status:** ✅ Production Ready - Fully Implemented & Tested
**Owner:** Eugene Cheok
**Created:** 2026-06-19
**Implemented:** 2026-06-19

## Quick Start

```bash
cd "/Users/eugenecheok/CSM Agent/Agents/shift-pattern-agent"
python3 shift_pattern_agent.py Input/sample-historical-schedule.csv
```

See [QUICKSTART.md](QUICKSTART.md) for detailed usage guide.
