#!/usr/bin/env python3
"""
Shift Upload Agent
Converts schedule files into Zendesk WFM import format
"""

import pandas as pd
import sys
from pathlib import Path
from datetime import datetime
from difflib import get_close_matches

class ShiftUploadAgent:
    def __init__(self, base_path=None):
        """Initialize the agent with paths to required input files"""
        if base_path is None:
            base_path = Path(__file__).parent
        else:
            base_path = Path(base_path)

        self.input_path = base_path / "Input"
        self.output_path = base_path / "Output"
        self.output_path.mkdir(exist_ok=True)

        # Load reference data
        self.agent_names = None
        self.task_field_keys = None
        self.load_reference_data()

    def load_reference_data(self):
        """Load agent names and task field keys"""
        print("Loading reference data...")

        # Load agent names
        agent_file = self.input_path / "agent names.csv"
        if not agent_file.exists():
            raise FileNotFoundError(f"Agent names file not found: {agent_file}")

        self.agent_names = pd.read_csv(agent_file)
        print(f"✓ Loaded {len(self.agent_names)} agents from roster")

        # Load task field keys
        task_file = self.input_path / "taskFieldKeys.csv"
        if not task_file.exists():
            raise FileNotFoundError(f"Task field keys file not found: {task_file}")

        self.task_field_keys = pd.read_csv(task_file)
        print(f"✓ Loaded {len(self.task_field_keys)} task mappings")

    def match_agent_name(self, input_name):
        """Match input agent name to roster using fuzzy matching"""
        # Try exact match first (case-insensitive)
        exact_match = self.agent_names[
            self.agent_names['Name'].str.lower() == input_name.lower()
        ]

        if not exact_match.empty:
            agent = exact_match.iloc[0]
            return {
                'name': agent['Name'],
                'email': agent['Email'],
                'status': agent['Status'],
                'match_type': 'exact'
            }

        # Try fuzzy matching
        all_names = self.agent_names['Name'].tolist()
        matches = get_close_matches(input_name, all_names, n=1, cutoff=0.7)

        if matches:
            matched_name = matches[0]
            agent = self.agent_names[self.agent_names['Name'] == matched_name].iloc[0]
            return {
                'name': agent['Name'],
                'email': agent['Email'],
                'status': agent['Status'],
                'match_type': 'fuzzy',
                'original': input_name
            }

        # No match found
        return None

    def match_task_name(self, input_task):
        """Match input task name to taskFieldKeys using fuzzy matching"""
        # Try exact match first (case-insensitive)
        exact_match = self.task_field_keys[
            self.task_field_keys['Task Name'].str.lower() == input_task.lower()
        ]

        if not exact_match.empty:
            task = exact_match.iloc[0]
            return {
                'taskType': task['Task Type'],
                'taskId': task['Task ID'],
                'taskName': task['Task Name'],
                'match_type': 'exact'
            }

        # Try fuzzy matching
        all_tasks = self.task_field_keys['Task Name'].tolist()
        matches = get_close_matches(input_task, all_tasks, n=1, cutoff=0.7)

        if matches:
            matched_task = matches[0]
            task = self.task_field_keys[
                self.task_field_keys['Task Name'] == matched_task
            ].iloc[0]
            return {
                'taskType': task['Task Type'],
                'taskId': task['Task ID'],
                'taskName': task['Task Name'],
                'match_type': 'fuzzy',
                'original': input_task
            }

        # No match found
        return None

    def format_timestamp(self, date_str, time_str, timezone="+00:00"):
        """Convert date and time to ISO 8601 format"""
        try:
            # Parse date
            if isinstance(date_str, str):
                date_obj = pd.to_datetime(date_str).date()
            else:
                date_obj = date_str.date() if hasattr(date_str, 'date') else date_str

            # Parse time
            if isinstance(time_str, str):
                time_obj = pd.to_datetime(time_str, format='%H:%M').time()
            else:
                time_obj = time_str.time() if hasattr(time_str, 'time') else time_str

            # Combine and format
            dt = datetime.combine(date_obj, time_obj)
            return dt.strftime(f"%Y-%m-%dT%H:%M:%S{timezone}")

        except Exception as e:
            raise ValueError(f"Error formatting timestamp: {date_str} {time_str} - {e}")

    def process_schedule(self, input_file, timezone="+00:00", output_file=None):
        """
        Process input schedule and convert to WFM format

        Expected input columns: Agent Name, Date, Start Time, End Time, Task
        """
        print(f"\nProcessing schedule: {input_file}")

        # Load input schedule
        input_df = pd.read_csv(input_file)
        print(f"✓ Loaded {len(input_df)} schedule entries")

        # Validate required columns
        required_cols = ['Agent Name', 'Date', 'Start Time', 'End Time', 'Task']
        missing_cols = [col for col in required_cols if col not in input_df.columns]
        if missing_cols:
            raise ValueError(f"Missing required columns: {missing_cols}")

        # Process each row
        output_rows = []
        warnings = []
        inactive_agents = set()
        unmapped_agents = set()
        unmapped_tasks = set()
        fuzzy_matches = []

        for idx, row in input_df.iterrows():
            # Match agent
            agent_match = self.match_agent_name(row['Agent Name'])

            if agent_match is None:
                unmapped_agents.add(row['Agent Name'])
                continue

            if agent_match['match_type'] == 'fuzzy':
                fuzzy_matches.append(
                    f"Agent: '{agent_match['original']}' → '{agent_match['name']}'"
                )

            # Check agent status
            if agent_match['status'] != 'Active':
                inactive_agents.add(agent_match['name'])
                continue

            # Match task
            task_match = self.match_task_name(row['Task'])

            if task_match is None:
                unmapped_tasks.add(row['Task'])
                continue

            if task_match['match_type'] == 'fuzzy':
                fuzzy_matches.append(
                    f"Task: '{task_match['original']}' → '{task_match['taskName']}'"
                )

            # Format timestamps
            start_time = self.format_timestamp(row['Date'], row['Start Time'], timezone)
            end_time = self.format_timestamp(row['Date'], row['End Time'], timezone)

            # Determine timeOffType
            time_off_type = ""
            if task_match['taskType'] == 'timeOff':
                # Simple heuristic: if shift is < 8 hours, it's partial
                start_dt = pd.to_datetime(start_time)
                end_dt = pd.to_datetime(end_time)
                duration_hours = (end_dt - start_dt).total_seconds() / 3600
                time_off_type = "partial" if duration_hours < 8 else "full-day"

            # Build output row
            output_rows.append({
                'agentName': agent_match['name'],
                'agentEmail': agent_match['email'],
                'taskType': task_match['taskType'],
                'taskId': task_match['taskId'],
                'taskName': task_match['taskName'],
                'timeOffType': time_off_type,
                'startTime': start_time,
                'endTime': end_time
            })

        # Create output DataFrame
        output_df = pd.DataFrame(output_rows)

        # Generate output filename
        if output_file is None:
            timestamp = datetime.now().strftime("%Y-%m-%d")
            output_file = self.output_path / f"schedule-import-{timestamp}.csv"

        # Save to CSV
        output_df.to_csv(output_file, index=False)

        # Report summary
        print(f"\n{'='*60}")
        print(f"PROCESSING COMPLETE")
        print(f"{'='*60}")
        print(f"✓ Generated {len(output_rows)} schedule entries")
        print(f"✓ Saved to: {output_file}")

        if inactive_agents:
            print(f"\n⚠ Excluded {len(inactive_agents)} inactive agents:")
            for agent in sorted(inactive_agents):
                print(f"  - {agent}")

        if unmapped_agents:
            print(f"\n❌ Could not map {len(unmapped_agents)} agent names:")
            for agent in sorted(unmapped_agents):
                print(f"  - {agent}")

        if unmapped_tasks:
            print(f"\n❌ Could not map {len(unmapped_tasks)} task names:")
            for task in sorted(unmapped_tasks):
                print(f"  - {task}")

        if fuzzy_matches:
            print(f"\n🔍 Fuzzy matches applied ({len(fuzzy_matches)}):")
            for match in fuzzy_matches[:10]:  # Show first 10
                print(f"  - {match}")
            if len(fuzzy_matches) > 10:
                print(f"  ... and {len(fuzzy_matches) - 10} more")

        print(f"{'='*60}\n")

        return output_file


def main():
    """Command-line interface"""
    if len(sys.argv) < 2:
        print("Usage: python shift_upload_agent.py <input_schedule.csv> [timezone]")
        print("\nExample:")
        print("  python shift_upload_agent.py schedule.csv")
        print("  python shift_upload_agent.py schedule.csv +08:00")
        sys.exit(1)

    input_file = sys.argv[1]
    timezone = sys.argv[2] if len(sys.argv) > 2 else "+00:00"

    try:
        agent = ShiftUploadAgent()
        output_file = agent.process_schedule(input_file, timezone)
        print(f"✅ SUCCESS! Import file ready: {output_file}")

    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
