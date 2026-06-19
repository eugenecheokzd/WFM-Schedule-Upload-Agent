# Shift Pattern Agent - Usage Guide

## Quick Start

```bash
# Basic usage
python3 shift_pattern_agent.py your_schedule.csv

# With custom tolerance
python3 shift_pattern_agent.py your_schedule.csv 30 3
```

## Input File Format

Your input schedule CSV must have these columns:

| Column | Description | Example |
|--------|-------------|---------|
| Agent Name | Full name or partial name | "Aaron Dutch" |
| Date | Date in any standard format | "2026-06-23" |
| Start Time | Time in HH:MM format | "09:00" |
| End Time | Time in HH:MM format | "17:00" |

### Example Input File

```csv
Agent Name,Date,Start Time,End Time
Aaron Dutch,2026-06-01,09:00,17:00
Aaron Dutch,2026-06-02,09:00,17:00
Aaron Dutch,2026-06-03,09:00,17:00
Abbie Dockerill,2026-06-01,14:00,22:00
Abbie Dockerill,2026-06-02,14:00,22:00
```

## How It Works

1. **Loads Schedule Data**
   - Reads CSV with agent names, dates, start/end times
   - Parses dates and times

2. **Detects Patterns**
   - Groups similar shifts (allowing for tolerance)
   - Counts occurrences across all agents
   - Identifies day-of-week distributions

3. **Analyzes Coverage**
   - Calculates what % of shifts each pattern covers
   - Identifies high-variance agents (inconsistent schedules)
   - Flags agents with insufficient data

4. **Generates Report**
   - Creates detailed analysis with template recommendations
   - Saves to `Output/pattern-analysis-YYYY-MM-DD-HHMMSS.txt`

## Parameters

### tolerance_minutes (default: 15)
How many minutes of variation to allow when grouping shifts as "the same pattern"

- **15 minutes:** 09:00-17:00 and 09:15-17:15 = same pattern
- **30 minutes:** 09:00-17:00 and 09:30-17:30 = same pattern
- **0 minutes:** Only exact matches count

**Recommendation:** Start with 15, increase to 30 if no patterns found.

### min_pattern_count (default: 2)
Minimum number of occurrences for something to be considered a "pattern"

- **2:** Any shift that appears 2+ times
- **5:** Only show shifts that appear 5+ times (more significant patterns)

**Recommendation:** Use 2 for initial analysis, 5 for production templates.

## Output Report Structure

### 1. Summary Statistics
```
Total Shifts: 55
Unique Agents: 11
Date Range: 2026-06-01 to 2026-06-05 (5 days)
```

### 2. Detected Patterns
```
Template 1: "09:00-17:00"
  Start Time:  09:00
  End Time:    17:00
  Duration:    8.0 hours
  Occurrences: 17 (30.9% of all shifts)
  Agents:      4
  Day Distribution:
    Monday   : 3
    Tuesday  : 4
  Agent List:  Aaron Dutch, Adam Stępień, Ana Jones, Anna Adamczyk
```

### 3. Coverage Summary
```
Pattern Coverage: 51/55 shifts (92.7%)
Top 3 patterns cover 38 shifts
```

### 4. Outliers & Exceptions
- **High Variance Agents:** Agents with >5 different patterns
- **Insufficient Data:** Agents with <3 shifts

### 5. Recommendations
- Number of templates to create
- Templates needed for 80% coverage
- Consolidation opportunities

## Example Use Cases

### Use Case 1: Analyze Monthly Schedule
```bash
python3 shift_pattern_agent.py june-schedule.csv
```

**Goal:** Identify recurring shift patterns across a month

### Use Case 2: Strict Pattern Matching
```bash
python3 shift_pattern_agent.py schedule.csv 0 5
```

**Goal:** Only show patterns with exact times that appear 5+ times

### Use Case 3: Lenient Pattern Matching
```bash
python3 shift_pattern_agent.py schedule.csv 30 2
```

**Goal:** Group shifts with ±30 minute variation

## Understanding the Results

### Good Pattern Coverage (>80%)
```
✓ 6 shift templates identified
✓ Top 5 templates cover 80% of shifts
```

**Action:** Create these templates in WFM and assign agents accordingly.

### Poor Pattern Coverage (<50%)
```
⚠ Pattern Coverage: 45/100 shifts (45%)
```

**Possible causes:**
- Highly variable schedules
- Insufficient data (too few shifts)
- Too strict tolerance

**Actions:**
- Increase tolerance_minutes to 30
- Collect more historical data
- Review if schedules are genuinely variable

### High Variance Agents
```
High Variance Agents (3):
  - Anny Lei: 12 different patterns across 20 shifts
```

**Interpretation:** These agents don't follow consistent patterns

**Actions:**
- Review if intentional (flex/on-call agents)
- Consider standardizing their schedule
- Create dedicated templates for these agents

## Integration with Shift Upload Agent

After running pattern analysis:

1. **Review detected patterns** in the output report
2. **Create shift templates** in Zendesk WFM based on top patterns
3. **Build new schedules** using these templates
4. **Use Shift Upload Agent** to convert schedules to WFM format

## Example Workflow

```bash
# Step 1: Analyze historical data
python3 shift_pattern_agent.py historical-may-2026.csv

# Review Output/pattern-analysis-*.txt

# Step 2: Create templates in WFM based on findings
# (Manual step in Zendesk WFM UI)

# Step 3: Build next month's schedule
# (Manual or automated)

# Step 4: Convert to WFM format
cd ../shift-upload-agent
python3 shift_upload_agent.py june-2026-schedule.csv +08:00
```

## Tips for Best Results

### Data Quality
- **Minimum 2 weeks** of data for reliable patterns
- **Include all agents** to see complete picture
- **Consistent formatting** in date/time columns

### Interpretation
- **30%+ occurrence** = Strong candidate for template
- **<5% occurrence** = Consider consolidating or treating as exception
- **Multiple patterns per agent** = Review for consistency

### Pattern Naming
The agent generates technical signatures like "09:00-17:00". When creating templates in WFM, use descriptive names:

- "09:00-17:00" → "Standard Day Shift"
- "07:00-15:00" → "Early Morning Shift"
- "14:00-22:00" → "Late Shift"
- "13:00-21:00" → "Afternoon Shift"

## Troubleshooting

**"No recurring patterns detected"**
- Increase tolerance_minutes: `python3 shift_pattern_agent.py file.csv 30`
- Decrease min_pattern_count: `python3 shift_pattern_agent.py file.csv 15 1`
- Check if you have enough data (needs 2+ weeks)

**"All agents show as high variance"**
- This may indicate truly variable schedules
- Review if data includes training days, PTO, etc.
- Consider analyzing by team or role

**"Pattern coverage is low"**
- Review outliers section for insights
- Check if breaks/lunch are included (may fragment patterns)
- Consider whether shift variation is intentional

## Requirements

- Python 3.7+
- pandas library

Install pandas:
```bash
pip3 install pandas
```

## File Locations

```
Agents/shift-pattern-agent/
├── shift_pattern_agent.py      # Main script
├── README.md                    # This file
├── Input/
│   └── sample-historical-schedule.csv
└── Output/
    └── pattern-analysis-*.txt   # Generated reports
```
