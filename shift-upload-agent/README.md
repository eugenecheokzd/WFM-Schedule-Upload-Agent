# Shift Upload Agent - Usage Guide

## Quick Start

```bash
# Basic usage (UTC timezone)
python shift_upload_agent.py your_schedule.csv

# With timezone specified
python shift_upload_agent.py your_schedule.csv +08:00
```

## Input File Format

Your input schedule CSV must have these columns:

| Column | Description | Example |
|--------|-------------|---------|
| Agent Name | Full name or partial name | "Aaron Dutch" or "Aaron" |
| Date | Date in any standard format | "2026-06-23" or "23/06/2026" |
| Start Time | Time in HH:MM format | "09:00" |
| End Time | Time in HH:MM format | "17:00" |
| Task | Task name | "Tier 2" or "-Tier 2" |

### Example Input File

```csv
Agent Name,Date,Start Time,End Time,Task
Aaron Dutch,2026-06-23,09:00,12:00,Tier 2
Aaron Dutch,2026-06-23,12:00,13:00,Lunch
Aaron Dutch,2026-06-23,13:00,17:00,Tier 2
Abbie Dockerill,2026-06-23,14:00,22:00,Tier 1
Adam Stępień,2026-06-23,09:00,17:00,Billing
```

## How It Works

1. **Loads Reference Data**
   - `Input/agent names.csv` → agent roster with emails
   - `Input/taskFieldKeys.csv` → task ID mappings

2. **Processes Each Schedule Entry**
   - Matches agent names (fuzzy matching if needed)
   - Extracts agent emails automatically
   - Matches task names to WFM task IDs
   - Filters out Inactive agents
   - Formats timestamps to ISO 8601

3. **Generates Output**
   - Creates `Output/schedule-import-YYYY-MM-DD.csv`
   - Format matches Zendesk WFM import requirements exactly

## Output Format

The generated CSV will have these columns:

```csv
agentName,agentEmail,taskType,taskId,taskName,timeOffType,startTime,endTime
Aaron Dutch,aaron.dutch@zendesk.com,workstream,a24e1c2d-85b6-4d18-bd8d-73417c835064,-Tier 2,,2026-06-23T09:00:00+08:00,2026-06-23T12:00:00+08:00
```

## Features

### ✅ Fuzzy Matching

The agent automatically handles:
- Name variations: "Aaron" → "Aaron Dutch"
- Task variations: "Tier 2" → "-Tier 2"
- Case differences: "TIER 2" → "-Tier 2"

All fuzzy matches are reported in the summary.

### ✅ Validation

Automatically checks for:
- Unmapped agent names
- Inactive agents (excluded from output)
- Unmapped task names
- Invalid timestamps

### ✅ Time-Off Handling

For `timeOff` task types, automatically sets:
- `timeOffType: "full-day"` if duration ≥ 8 hours
- `timeOffType: "partial"` if duration < 8 hours

## Error Handling

### Unmapped Agent Names
```
❌ Could not map 2 agent names:
  - John Smith
  - Jane Doe
```

**Solution:** Check spelling or add agents to `Input/agent names.csv`

### Unmapped Task Names
```
❌ Could not map 1 task names:
  - Support Tier 5
```

**Solution:** Add task to `Input/taskFieldKeys.csv` or use existing task name

### Inactive Agents
```
⚠ Excluded 1 inactive agents:
  - Abdulla (Agent)
```

**Info:** Agents with Status = "Inactive" are automatically excluded

## Timezone Handling

**Default:** UTC (`+00:00`)

**Specify timezone:**
```bash
# Singapore/APAC
python shift_upload_agent.py schedule.csv +08:00

# Central European Time
python shift_upload_agent.py schedule.csv +01:00

# US Eastern
python shift_upload_agent.py schedule.csv -05:00
```

**Note:** All entries in the same file will use the same timezone.

## Example Output Summary

```
============================================================
PROCESSING COMPLETE
============================================================
✓ Generated 145 schedule entries
✓ Saved to: Output/schedule-import-2026-06-23.csv

⚠ Excluded 3 inactive agents:
  - Abdulla (Agent)
  - Abdullah Ali (Agent)
  - Alberto (Agent)

🔍 Fuzzy matches applied (5):
  - Agent: 'Aaron' → 'Aaron Dutch'
  - Task: 'Tier 2' → '-Tier 2'
  - Task: 'Lunch Break' → 'Lunch'
============================================================
```

## Next Steps

1. Review the generated CSV: `Output/schedule-import-YYYY-MM-DD.csv`
2. Check the summary for any warnings or unmapped entries
3. Import the CSV into Zendesk WFM

## Troubleshooting

**Import fails in Zendesk WFM:**
- Check that all taskIds exist in your WFM instance
- Verify timestamps are in correct timezone
- Ensure agent emails match WFM user accounts

**Agent names not matching:**
- Use full names from `Input/agent names.csv`
- Check for special characters or formatting
- Adjust fuzzy matching cutoff if needed (edit script)

**Task names not matching:**
- Check exact names in `Input/taskFieldKeys.csv`
- Note hyphens: "-Tier 1" vs "Tier 1"
- Use fuzzy matching or update task names

## Requirements

- Python 3.7+
- pandas library

Install pandas:
```bash
pip install pandas
```

## File Locations

```
Agents/shift-upload-agent/
├── shift_upload_agent.py     # Main script
├── README.md                  # This file
├── Input/
│   ├── agent names.csv        # Agent roster (required)
│   ├── taskFieldKeys.csv      # Task mappings (required)
│   └── importScheduleTemplate.csv  # Format reference
└── Output/
    └── schedule-import-*.csv  # Generated files
```
