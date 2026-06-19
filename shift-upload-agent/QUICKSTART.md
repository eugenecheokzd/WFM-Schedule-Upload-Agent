# Shift Upload Agent - Quick Start

## ✅ Agent 2 is Ready!

The **Shift Upload Agent** is fully implemented and tested. It converts schedule files into Zendesk WFM import format.

## One-Minute Setup

```bash
# Navigate to the agent folder
cd "/Users/eugenecheok/CSM Agent/Agents/shift-upload-agent"

# Install pandas (one-time only)
pip3 install pandas

# Test with sample data
python3 shift_upload_agent.py Input/sample-schedule.csv +08:00
```

## Usage

```bash
# Basic usage
python3 shift_upload_agent.py your_schedule.csv +08:00

# Check output
ls -lh Output/
```

## Input Format

Your CSV must have these 5 columns:

```csv
Agent Name,Date,Start Time,End Time,Task
Aaron Dutch,2026-06-23,09:00,12:00,-Tier 2
Aaron Dutch,2026-06-23,12:00,13:00,Lunch
Aaron Dutch,2026-06-23,13:00,17:00,-Tier 2
```

## What It Does

1. ✅ Matches agent names from your roster
2. ✅ Auto-extracts email addresses  
3. ✅ Maps task names to WFM task IDs
4. ✅ Filters out inactive agents
5. ✅ Generates WFM-ready CSV

## Output

Location: `Output/schedule-import-YYYY-MM-DD.csv`

Ready to import directly into Zendesk WFM!

## Features

- **Fuzzy Matching:** "Aaron" → "Aaron Dutch" automatically
- **Validation:** Flags unmapped agents/tasks
- **Status Filtering:** Excludes inactive agents
- **ISO 8601 Timestamps:** Properly formatted for WFM

## Example Run

```
Loading reference data...
✓ Loaded 509 agents from roster
✓ Loaded 26 task mappings

Processing schedule: Input/sample-schedule.csv
✓ Loaded 12 schedule entries

============================================================
PROCESSING COMPLETE
============================================================
✓ Generated 12 schedule entries
✓ Saved to: Output/schedule-import-2026-06-19.csv
============================================================
```

## Common Issues

**"ModuleNotFoundError: No module named 'pandas'"**
```bash
pip3 install pandas
```

**"Could not map agent names"**
- Check spelling against `Input/agent names.csv`
- Use full names or close partial names

**"Could not map task names"**
- Check exact task names in `Input/taskFieldKeys.csv`
- Note: "-Tier 1" ≠ "Tier 1" (hyphen matters for exact match)

## Next: Build Agent 1

Agent 2 (Shift Upload) is **complete and working**!

Ready to build Agent 1 (Shift Pattern Analyzer) when you are.

---

**Status:** ✅ Production Ready  
**Last Updated:** 2026-06-19
