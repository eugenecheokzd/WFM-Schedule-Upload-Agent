# Shift Pattern Agent - Quick Start

## ✅ Agent 1 is Ready!

The **Shift Pattern Agent** analyzes schedule files to detect recurring shift patterns.

## One-Minute Setup

```bash
# Navigate to the agent folder
cd "/Users/eugenecheok/CSM Agent/Agents/shift-pattern-agent"

# Pandas should already be installed (used by Agent 2)
# If not: pip3 install pandas

# Test with sample data
python3 shift_pattern_agent.py Input/sample-historical-schedule.csv
```

## Usage

```bash
# Basic analysis
python3 shift_pattern_agent.py your_schedule.csv

# Custom tolerance (±30 minutes)
python3 shift_pattern_agent.py your_schedule.csv 30

# Custom tolerance and minimum count
python3 shift_pattern_agent.py your_schedule.csv 30 5

# Check output
cat Output/pattern-analysis-*.txt
```

## Input Format

Your CSV must have these 4 columns:

```csv
Agent Name,Date,Start Time,End Time
Aaron Dutch,2026-06-01,09:00,17:00
Aaron Dutch,2026-06-02,09:00,17:00
Abbie Dockerill,2026-06-01,14:00,22:00
```

## What It Does

1. ✅ Analyzes historical schedule data
2. ✅ Detects recurring shift patterns
3. ✅ Groups similar shifts (with tolerance)
4. ✅ Identifies coverage percentages
5. ✅ Flags high-variance agents
6. ✅ Generates detailed report

## Output

Location: `Output/pattern-analysis-YYYY-MM-DD-HHMMSS.txt`

### Sample Output

```
======================================================================
SHIFT PATTERN ANALYSIS
======================================================================

Total Shifts: 55
Unique Agents: 11
Date Range: 2026-06-01 to 2026-06-05 (5 days)

======================================================================
DETECTED SHIFT PATTERNS
======================================================================

Template 1: "09:00-17:00"
  Duration:    8.0 hours
  Occurrences: 17 (30.9% of all shifts)
  Agents:      4
  Agent List:  Aaron Dutch, Adam Stępień, Ana Jones, Anna Adamczyk

Template 2: "07:00-15:00"
  Duration:    8.0 hours
  Occurrences: 11 (20.0% of all shifts)
  Agents:      3
  Agent List:  Alex Nozoe, Andre Lee, Anny Lei

======================================================================
COVERAGE SUMMARY
======================================================================

Pattern Coverage: 51/55 shifts (92.7%)
Top 3 patterns cover 38 shifts

======================================================================
RECOMMENDATIONS
======================================================================

✓ 6 shift templates identified
✓ Top 5 templates cover 80% of shifts

Next Steps:
  1. Create 5 core shift templates in Zendesk WFM
  2. Review 0 high-variance agents for scheduling consistency
  3. Consider consolidating templates with <5% usage
```

## Parameters Explained

### tolerance_minutes (default: 15)
- **15:** Groups 09:00-17:00 and 09:15-17:15 as same pattern
- **30:** More lenient, groups wider variations
- **0:** Only exact matches

### min_pattern_count (default: 2)
- **2:** Show any pattern appearing 2+ times
- **5:** Only show significant patterns (5+ occurrences)

## Common Use Cases

### 1. Initial Analysis (recommended settings)
```bash
python3 shift_pattern_agent.py june-schedule.csv
```

### 2. Strict Pattern Detection
```bash
python3 shift_pattern_agent.py june-schedule.csv 0 5
```
Only shows exact-match patterns with 5+ occurrences.

### 3. Lenient Pattern Detection
```bash
python3 shift_pattern_agent.py june-schedule.csv 30 2
```
Groups shifts with ±30 minute variation.

## Integration with Agent 2

**Complete Workflow:**

1. **Analyze patterns** (Agent 1) → Identify shift templates
2. **Create templates** in Zendesk WFM (manual step)
3. **Build schedule** using templates
4. **Convert to WFM format** (Agent 2) → Upload ready

```bash
# Step 1: Analyze historical data
cd shift-pattern-agent
python3 shift_pattern_agent.py may-schedule.csv

# Review the output report

# Step 2 & 3: Create templates and build June schedule in WFM

# Step 4: Convert June schedule to import format
cd ../shift-upload-agent
python3 shift_upload_agent.py june-schedule.csv +08:00
```

## Understanding Results

### ✅ Good Pattern Coverage (>80%)
- Strong candidate templates identified
- Ready to create in WFM

### ⚠ Low Pattern Coverage (<50%)
**Try:**
- Increase tolerance: `python3 shift_pattern_agent.py file.csv 30`
- Collect more data (need 2+ weeks minimum)
- Review if schedules are genuinely variable

### 🔍 High Variance Agents
Agents with many different shift patterns:
- Could be flex/on-call agents
- May need schedule standardization
- Consider dedicated templates

## Tips

### Data Quality
- ✅ **2+ weeks** of historical data
- ✅ **All agents** included
- ✅ **Consistent date/time formats**

### Pattern Thresholds
- **30%+ coverage** = Strong template candidate
- **10-30% coverage** = Secondary template
- **<5% coverage** = Consider consolidating or treating as exception

## Test Results

Tested with sample data:
```
✓ Analyzed 55 shifts across 11 agents
✓ Identified 6 distinct patterns
✓ 92.7% pattern coverage
✓ Top 5 templates cover 80% of shifts
```

---

**Status:** ✅ Production Ready  
**Last Updated:** 2026-06-19
