#!/usr/bin/env python3
"""
Shift Pattern Agent
Analyzes schedule files to detect recurring shift patterns
"""

import pandas as pd
import sys
from pathlib import Path
from datetime import datetime, timedelta
from collections import Counter, defaultdict

class ShiftPatternAgent:
    def __init__(self, base_path=None):
        """Initialize the agent with paths"""
        if base_path is None:
            base_path = Path(__file__).parent
        else:
            base_path = Path(base_path)

        self.input_path = base_path / "Input"
        self.output_path = base_path / "Output"
        self.output_path.mkdir(exist_ok=True)

    def parse_time(self, time_str):
        """Parse time string to time object"""
        if pd.isna(time_str):
            return None

        if isinstance(time_str, str):
            # Try common time formats
            for fmt in ['%H:%M:%S', '%H:%M', '%I:%M:%S %p', '%I:%M %p']:
                try:
                    return datetime.strptime(time_str.strip(), fmt).time()
                except ValueError:
                    continue
        elif hasattr(time_str, 'time'):
            return time_str.time()

        return time_str

    def calculate_duration(self, start_time, end_time):
        """Calculate duration in hours between start and end time"""
        if start_time is None or end_time is None:
            return 0

        # Handle times that cross midnight
        start_dt = datetime.combine(datetime.today(), start_time)
        end_dt = datetime.combine(datetime.today(), end_time)

        if end_dt < start_dt:
            end_dt += timedelta(days=1)

        duration = (end_dt - start_dt).total_seconds() / 3600
        return round(duration, 2)

    def format_time(self, time_obj):
        """Format time object to HH:MM string"""
        if time_obj is None:
            return "N/A"
        return time_obj.strftime('%H:%M')

    def create_shift_signature(self, start_time, end_time, tolerance_minutes=15):
        """
        Create a signature for a shift, allowing for small variations
        Rounds to nearest tolerance interval
        """
        if start_time is None or end_time is None:
            return None

        # Round to nearest tolerance
        start_minutes = start_time.hour * 60 + start_time.minute
        end_minutes = end_time.hour * 60 + end_time.minute

        # Round to nearest tolerance_minutes
        start_rounded = round(start_minutes / tolerance_minutes) * tolerance_minutes
        end_rounded = round(end_minutes / tolerance_minutes) * tolerance_minutes

        # Convert back to HH:MM format
        start_str = f"{start_rounded // 60:02d}:{start_rounded % 60:02d}"
        end_str = f"{end_rounded // 60:02d}:{end_rounded % 60:02d}"

        return f"{start_str}-{end_str}"

    def analyze_schedule(self, input_file, tolerance_minutes=15, min_pattern_count=2):
        """
        Analyze schedule file and detect patterns

        Parameters:
        - input_file: Path to schedule CSV
        - tolerance_minutes: Minutes of variation to consider "same" shift (default: 15)
        - min_pattern_count: Minimum occurrences to be considered a pattern (default: 2)
        """
        print(f"Analyzing schedule: {input_file}")
        print(f"Tolerance: ±{tolerance_minutes} minutes")
        print(f"Minimum pattern occurrences: {min_pattern_count}\n")

        # Load schedule
        df = pd.read_csv(input_file)
        print(f"✓ Loaded {len(df)} schedule entries")

        # Validate required columns
        required_cols = ['Agent Name', 'Date', 'Start Time', 'End Time']
        missing_cols = [col for col in required_cols if col not in df.columns]
        if missing_cols:
            raise ValueError(f"Missing required columns: {missing_cols}")

        # Parse dates and times
        df['Date'] = pd.to_datetime(df['Date'])
        df['Start Time Parsed'] = df['Start Time'].apply(self.parse_time)
        df['End Time Parsed'] = df['End Time'].apply(self.parse_time)
        df['Duration'] = df.apply(
            lambda row: self.calculate_duration(row['Start Time Parsed'], row['End Time Parsed']),
            axis=1
        )
        df['Day of Week'] = df['Date'].dt.day_name()

        # Create shift signature for pattern matching
        df['Shift Signature'] = df.apply(
            lambda row: self.create_shift_signature(
                row['Start Time Parsed'],
                row['End Time Parsed'],
                tolerance_minutes
            ),
            axis=1
        )

        # Get date range
        date_range = f"{df['Date'].min().strftime('%Y-%m-%d')} to {df['Date'].max().strftime('%Y-%m-%d')}"
        total_days = (df['Date'].max() - df['Date'].min()).days + 1

        # Count unique agents
        unique_agents = df['Agent Name'].nunique()
        agents_list = df['Agent Name'].unique()

        # Analyze patterns
        pattern_counts = Counter(df['Shift Signature'].dropna())

        # Build detailed pattern information
        patterns = []
        for signature, count in pattern_counts.most_common():
            if count < min_pattern_count:
                continue

            # Get all shifts matching this pattern
            pattern_shifts = df[df['Shift Signature'] == signature]

            # Extract start/end times
            start_time = pattern_shifts['Start Time Parsed'].iloc[0]
            end_time = pattern_shifts['End Time Parsed'].iloc[0]
            duration = pattern_shifts['Duration'].iloc[0]

            # Get agents using this pattern
            agents_using = pattern_shifts['Agent Name'].unique()
            agent_count = len(agents_using)

            # Get day distribution
            day_distribution = pattern_shifts['Day of Week'].value_counts().to_dict()

            # Calculate percentage
            percentage = (count / len(df)) * 100

            patterns.append({
                'signature': signature,
                'start_time': start_time,
                'end_time': end_time,
                'duration': duration,
                'count': count,
                'percentage': percentage,
                'agent_count': agent_count,
                'agents': sorted(agents_using),
                'day_distribution': day_distribution
            })

        # Analyze agent consistency
        agent_pattern_counts = defaultdict(set)
        for _, row in df.iterrows():
            if pd.notna(row['Shift Signature']):
                agent_pattern_counts[row['Agent Name']].add(row['Shift Signature'])

        # Identify outliers
        high_variance_agents = []
        low_data_agents = []

        for agent in agents_list:
            agent_shifts = df[df['Agent Name'] == agent]
            shift_count = len(agent_shifts)
            unique_patterns = len(agent_pattern_counts[agent])

            if shift_count < 3:
                low_data_agents.append((agent, shift_count))
            elif unique_patterns > 5:  # More than 5 different patterns
                high_variance_agents.append((agent, unique_patterns, shift_count))

        # Generate report
        report = self.generate_report(
            input_file=input_file,
            date_range=date_range,
            total_days=total_days,
            total_shifts=len(df),
            unique_agents=unique_agents,
            patterns=patterns,
            high_variance_agents=high_variance_agents,
            low_data_agents=low_data_agents,
            tolerance_minutes=tolerance_minutes,
            df=df
        )

        # Save report
        timestamp = datetime.now().strftime("%Y-%m-%d-%H%M%S")
        report_file = self.output_path / f"pattern-analysis-{timestamp}.txt"

        with open(report_file, 'w', encoding='utf-8') as f:
            f.write(report)

        print(report)
        print(f"\n✓ Report saved to: {report_file}")

        return report_file, patterns

    def generate_report(self, input_file, date_range, total_days, total_shifts,
                       unique_agents, patterns, high_variance_agents,
                       low_data_agents, tolerance_minutes, df):
        """Generate formatted analysis report"""

        report = []
        report.append("=" * 70)
        report.append("SHIFT PATTERN ANALYSIS")
        report.append("=" * 70)
        report.append("")
        report.append(f"Input File: {Path(input_file).name}")
        report.append(f"Analysis Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report.append(f"Date Range: {date_range} ({total_days} days)")
        report.append(f"Total Shifts: {total_shifts}")
        report.append(f"Unique Agents: {unique_agents}")
        report.append(f"Pattern Tolerance: ±{tolerance_minutes} minutes")
        report.append("")

        # Pattern summary
        report.append("=" * 70)
        report.append("DETECTED SHIFT PATTERNS")
        report.append("=" * 70)
        report.append("")

        if not patterns:
            report.append("⚠ No recurring patterns detected with current settings.")
            report.append("Consider increasing tolerance or decreasing minimum pattern count.")
        else:
            for idx, pattern in enumerate(patterns, 1):
                report.append(f"Template {idx}: \"{pattern['signature']}\"")
                report.append("-" * 50)
                report.append(f"  Start Time:  {self.format_time(pattern['start_time'])}")
                report.append(f"  End Time:    {self.format_time(pattern['end_time'])}")
                report.append(f"  Duration:    {pattern['duration']} hours")
                report.append(f"  Occurrences: {pattern['count']} ({pattern['percentage']:.1f}% of all shifts)")
                report.append(f"  Agents:      {pattern['agent_count']}")

                # Day distribution
                if pattern['day_distribution']:
                    report.append(f"  Day Distribution:")
                    for day, count in sorted(pattern['day_distribution'].items(),
                                            key=lambda x: ['Monday', 'Tuesday', 'Wednesday',
                                                          'Thursday', 'Friday', 'Saturday',
                                                          'Sunday'].index(x[0])):
                        report.append(f"    {day:9s}: {count}")

                # List agents (show first 10)
                if len(pattern['agents']) <= 10:
                    agent_list = ', '.join(pattern['agents'])
                else:
                    agent_list = ', '.join(pattern['agents'][:10]) + f" ... and {len(pattern['agents']) - 10} more"
                report.append(f"  Agent List:  {agent_list}")
                report.append("")

        # Coverage analysis
        report.append("=" * 70)
        report.append("COVERAGE SUMMARY")
        report.append("=" * 70)
        report.append("")

        total_pattern_coverage = sum(p['count'] for p in patterns)
        coverage_pct = (total_pattern_coverage / total_shifts * 100) if total_shifts > 0 else 0
        report.append(f"Pattern Coverage: {total_pattern_coverage}/{total_shifts} shifts ({coverage_pct:.1f}%)")
        report.append(f"Top {min(3, len(patterns))} patterns cover {sum(p['count'] for p in patterns[:3])} shifts")
        report.append("")

        # Outliers
        report.append("=" * 70)
        report.append("OUTLIERS & EXCEPTIONS")
        report.append("=" * 70)
        report.append("")

        if high_variance_agents:
            report.append(f"High Variance Agents ({len(high_variance_agents)}):")
            report.append("(Agents with many different shift patterns)")
            for agent, pattern_count, shift_count in high_variance_agents:
                report.append(f"  - {agent}: {pattern_count} different patterns across {shift_count} shifts")
            report.append("")

        if low_data_agents:
            report.append(f"Insufficient Data ({len(low_data_agents)} agents):")
            report.append("(Agents with fewer than 3 shifts)")
            for agent, shift_count in low_data_agents[:10]:
                report.append(f"  - {agent}: {shift_count} shift(s)")
            if len(low_data_agents) > 10:
                report.append(f"  ... and {len(low_data_agents) - 10} more")
            report.append("")

        # Recommendations
        report.append("=" * 70)
        report.append("RECOMMENDATIONS")
        report.append("=" * 70)
        report.append("")

        if patterns:
            # Calculate how many templates would cover 80% of shifts
            cumulative = 0
            templates_for_80 = 0
            for pattern in patterns:
                cumulative += pattern['count']
                templates_for_80 += 1
                if cumulative / total_shifts >= 0.8:
                    break

            report.append(f"✓ {len(patterns)} shift templates identified")
            report.append(f"✓ Top {templates_for_80} templates cover 80% of shifts")
            report.append("")
            report.append("Next Steps:")
            report.append(f"  1. Create {len(patterns[:5])} core shift templates in Zendesk WFM")
            report.append(f"  2. Review {len(high_variance_agents)} high-variance agents for scheduling consistency")
            report.append(f"  3. Consider consolidating templates with <5% usage")
        else:
            report.append("⚠ No clear patterns detected. Recommendations:")
            report.append("  1. Increase tolerance_minutes parameter (try 30 minutes)")
            report.append("  2. Ensure schedule data covers multiple weeks")
            report.append("  3. Check if shifts are truly variable or need more data")

        report.append("")
        report.append("=" * 70)

        return '\n'.join(report)


def main():
    """Command-line interface"""
    if len(sys.argv) < 2:
        print("Usage: python shift_pattern_agent.py <schedule.csv> [tolerance_minutes] [min_pattern_count]")
        print("\nExample:")
        print("  python shift_pattern_agent.py schedule.csv")
        print("  python shift_pattern_agent.py schedule.csv 15 2")
        print("\nParameters:")
        print("  tolerance_minutes  - Allow ±N minutes variation (default: 15)")
        print("  min_pattern_count  - Minimum occurrences to be a pattern (default: 2)")
        sys.exit(1)

    input_file = sys.argv[1]
    tolerance = int(sys.argv[2]) if len(sys.argv) > 2 else 15
    min_count = int(sys.argv[3]) if len(sys.argv) > 3 else 2

    try:
        agent = ShiftPatternAgent()
        report_file, patterns = agent.analyze_schedule(input_file, tolerance, min_count)
        print(f"\n✅ SUCCESS! Analysis complete: {report_file}")

    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
