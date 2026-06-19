# Shift Upload Agent

## Purpose

Build a CSV file formatted for import into Zendesk WFM scheduling feature. This agent takes schedule data and transforms it into the exact format required by Zendesk WFM, using task field mappings and the import template structure.

## Critical Input Files

### 1. Agent Names (`agent names.csv`)

Master roster of all agents in Zendesk WFM. **This file is essential** — provides the mapping between agent names and their email addresses, plus metadata about their roles, teams, and workstreams.

**Structure:**
- `WFM ID` — Unique identifier in Zendesk WFM
- `Name` — Agent's full name (used for matching)
- `Email` — Agent's email address (required for schedule import)
- `Role` — Agent, Admin, Team lead, etc.
- `Zendesk Default Group` — Default group assignment
- `Teams` — Team assignments (comma-separated)
- `Workstreams` — Available workstreams (comma-separated)
- `Location` — Geographic region (AMER, APAC, Europe, etc.)
- `Shift` — Current shift assignment
- `Status` — Active or Inactive
- `Tracking` — Tracking settings

**Example:**
```csv
WFM ID,Name,Email,Role,Zendesk Default Group,Teams,Workstreams,Location,Shift,Status,Tracking
11027473813647,"Aaron Dutch",aaron.dutch@zendesk.com,Admin,"Tier 2","Quincys Team, Matts Team","Billing Emails, Tier 4, -Tier 3, Billing, -Tier 2, Chat - Tier 2, Messaging, -Tier 1, Voice",AMER,"AM shift (M-F)",Active,
```

**Usage:**
- Match agent names from input schedules to this roster
- Extract correct email addresses automatically
- Validate agents are Active before including in schedule
- Filter by Location, Team, or Workstream if needed

**Location:** `Agents/shift-upload-agent/Input/agent names.csv`

### 2. Task Field Keys (`taskFieldKeys.csv`)

Maps task names to their Zendesk WFM task IDs and types. **This file is essential** — without it, the agent cannot generate valid schedule imports.

**Structure:**
- `Task Type` — workstream, multitask, generalTask, or timeOff
- `Task ID` — UUID that Zendesk WFM uses internally
- `Task Name` — Human-readable task name

**Example:**
```csv
Task Type,Task ID,Task Name
workstream,bea5d054-f6d7-4c7b-b609-0710fd67478f,-Tier 1
generalTask,a1388da9-a7d0-4a93-bc71-20ae44c5b1d8,Lunch
timeOff,fb74af0c-03a7-429f-b35e-a96539fb77c9,Vacation
```

**Location:** `Agents/shift-upload-agent/Input/taskFieldKeys.csv`

### 3. Import Schedule Template (`importScheduleTemplate.csv`)

Defines the exact CSV format that Zendesk WFM expects for bulk schedule import.

**Required Columns:**
- `agentName` — Agent's full name
- `agentEmail` — Agent's email address
- `taskType` — Type from taskFieldKeys (workstream, multitask, generalTask, timeOff)
- `taskId` — UUID from taskFieldKeys
- `taskName` — Name from taskFieldKeys
- `timeOffType` — For timeOff tasks: "full-day" or "partial" (leave empty for other task types)
- `startTime` — ISO 8601 format with timezone (e.g., 2022-06-20T10:00:00+02:00)
- `endTime` — ISO 8601 format with timezone

**Example:**
```csv
agentName,agentEmail,taskType,taskId,taskName,timeOffType,startTime,endTime
Stefán,stefan@tymeshift.com,workstream,bd3c6af5-46e3-4735-a79d-40a96ccc4998,Email - Billing,,2022-06-20T10:00:00+02:00,2022-06-20T16:45:00+02:00
Stefán,stefan@tymeshift.com,generalTask,96055,Lunch,,2022-06-20T16:45:00+02:00,2022-06-20T17:45:00+02:00
MJ Marques,mj.marques@tymeshift.com,timeOff,c26e619f-9f9b-4607-b9f9-59638c8feed4,Personal emergency,partial,2022-06-20T17:45:00+02:00,2022-06-20T19:00:00+02:00
```

**Location:** `Agents/shift-upload-agent/Input/importScheduleTemplate.csv`

## Agent Workflow

### Input Processing

The agent accepts schedule data in various formats:
- Google Sheets export
- Excel files (.xlsx, .xls)
- CSV files with agent/date/time information
- Manual input via conversation

### Transformation Logic

1. **Parse Input Schedule** — Extract agent names, dates, start/end times, and task assignments
2. **Match Agent Names** — Look up each agent in `agent names.csv` to get their email address
3. **Lookup Task Mappings** — Match task names to taskType and taskId from `taskFieldKeys.csv`
4. **Format Timestamps** — Convert input times to ISO 8601 format (timezone handling: TBD/user-specified)
5. **Handle Time Off** — Set timeOffType to "full-day" or "partial" based on shift duration
6. **Validate Agents** — Ensure all agents are Active status before including in output
7. **Validate Output** — Ensure all required fields are populated and UUIDs match taskFieldKeys

**Simplified Scope (v1):**
- Timezone handling: Out of scope — user will provide timestamps in correct format or specify timezone
- Break insertion: Out of scope — breaks must be in input schedule

### Output

**File:** CSV matching the exact structure of `importScheduleTemplate.csv`

**Location:** `Agents/shift-upload-agent/Output/schedule-import-[date].csv`

**Validation Checklist:**
- [ ] All agents exist in agent names.csv
- [ ] All agents have Active status
- [ ] All agent emails successfully resolved
- [ ] All taskIds exist in taskFieldKeys.csv
- [ ] All timestamps are ISO 8601 with timezone
- [ ] timeOffType is set only for timeOff task types
- [ ] No missing required fields
- [ ] Start time < End time for all rows

## Common Use Cases

### Use Case 1: Convert External Schedule to WFM Format

**Input:** Excel file with columns: Agent Name, Date, Shift Start, Shift End, Task
**Output:** WFM-ready CSV with proper task IDs and ISO timestamps

### Use Case 2: Bulk Time-Off Import

**Input:** List of agents with vacation dates
**Output:** CSV with timeOff task type, proper UUID, and full-day/partial designation

### Use Case 3: Weekly Schedule Upload

**Input:** Weekly roster with multiple shifts per agent
**Output:** CSV with one row per shift block, including breaks and task switches

## Agent Capabilities

- **Agent Name Matching:** Fuzzy matching between input names and agent names.csv roster
- **Email Resolution:** Automatic lookup from agent names.csv
- **Task Matching:** Fuzzy matching between input task names and taskFieldKeys
- **Status Filtering:** Automatically exclude Inactive agents from output
- **Validation:** Pre-flight check before generating final CSV
- **Error Reporting:** Flag unmapped agents, unmapped tasks, invalid times, or missing data

## Error Handling

**Unmapped Agent Names:**
- Agent will flag names that don't exist in agent names.csv
- Attempt fuzzy matching for close names (e.g., "Aaron" → "Aaron Dutch")
- Prompt user to confirm fuzzy matches or provide correct name
- Warn if agent Status is Inactive

**Unmapped Task Names:**
- Agent will flag tasks that don't exist in taskFieldKeys.csv
- Attempt fuzzy matching for close task names (e.g., "Tier 1" → "-Tier 1")
- Prompt user to either add to taskFieldKeys or map to existing task

**Invalid Timestamps:**
- Agent will convert to ISO 8601 or flag if conversion fails
- User must provide timezone information or timestamps must already include timezone offset

**Overlapping Shifts:**
- Agent will detect and warn about time conflicts for the same agent

**Missing Email Addresses:**
- If agent exists in roster but email field is empty, flag for manual entry

## Integration with Shift Pattern Agent

These two agents can work together:
1. **Shift Pattern Agent** analyzes existing schedules and identifies templates
2. **Shift Upload Agent** uses those templates to build new schedules for WFM import

**Workflow:**
1. Run Shift Pattern Agent on historical data → get shift templates
2. Create new schedule using templates (manual or automated)
3. Run Shift Upload Agent to convert to WFM CSV format
4. Import CSV into Zendesk WFM

## Example Execution

```
User: "I need to upload next week's schedule for the APAC team"

Agent: 
1. Reads agent names.csv to get APAC agent roster
2. Reads taskFieldKeys.csv for task mappings
3. Asks for schedule source (file upload or manual entry)
4. Processes schedule data
5. Matches agent names to roster (fuzzy matching if needed)
6. Extracts agent emails from agent names.csv
7. Filters out any Inactive agents
8. Matches tasks to taskType and taskId UUIDs
9. Formats timestamps as ISO 8601 with +08:00 timezone (APAC default)
10. Validates output against importScheduleTemplate.csv
11. Generates schedule-import-2026-06-23.csv
12. Saves to Output/ folder
13. Provides summary: "Generated 145 shift entries for 23 agents (3 inactive agents excluded)"
```

## Implementation Notes

**Technology Stack:** TBD (Python script, Claude agent, etc.)

**Dependencies:**
- CSV parsing (Python csv module or pandas)
- Datetime handling with timezone support (datetime, pytz, or dateutil)
- UUID validation
- Fuzzy string matching for task name lookup (fuzzywuzzy, difflib)

**Execution Mode:**
- CLI tool with file upload
- Conversational agent via Claude Code
- Web interface (future enhancement)

---

**Status:** Documented, ready for implementation
**Owner:** Eugene Cheok
**Created:** 2026-06-19
**Related:** Shift Pattern Agent
