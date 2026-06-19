"""
WFM Scheduling Agents - Streamlit Web Application
A user-friendly web interface for Pattern Analysis and Schedule Upload conversion
"""

import streamlit as st
import pandas as pd
import sys
from pathlib import Path
from datetime import datetime
from io import StringIO, BytesIO
import traceback

# Add parent directories to path to import the agents
sys.path.append(str(Path(__file__).parent.parent / "shift-pattern-agent"))
sys.path.append(str(Path(__file__).parent.parent / "shift-upload-agent"))

from shift_pattern_agent import ShiftPatternAgent
from shift_upload_agent import ShiftUploadAgent

# Page config
st.set_page_config(
    page_title="WFM Scheduling Agents",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .success-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        color: #155724;
        margin: 1rem 0;
    }
    .error-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #f8d7da;
        border: 1px solid #f5c6cb;
        color: #721c24;
        margin: 1rem 0;
    }
    .info-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #d1ecf1;
        border: 1px solid #bee5eb;
        color: #0c5460;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="main-header">🚀 WFM Scheduling Agents</div>', unsafe_allow_html=True)
st.markdown("---")

# Sidebar
with st.sidebar:
    st.image("https://upload.wikimedia.org/wikipedia/commons/4/4a/Zendesk_logo.svg", width=200)
    st.markdown("## About")
    st.info("""
    **WFM Scheduling Agents** help you:

    🔍 **Pattern Analyzer**: Detect recurring shift patterns in historical schedules

    📤 **Upload Converter**: Convert schedules to Zendesk WFM import format
    """)

    st.markdown("---")
    st.markdown("### Quick Help")
    st.markdown("""
    1. Select an agent
    2. Upload your CSV file
    3. Configure settings
    4. Click Process
    5. Download results
    """)

# Main content
agent_choice = st.radio(
    "Select Agent:",
    ["🔍 Pattern Analyzer", "📤 Upload Converter"],
    horizontal=True
)

st.markdown("---")

# Agent 1: Pattern Analyzer
if agent_choice == "🔍 Pattern Analyzer":
    st.header("🔍 Shift Pattern Analyzer")
    st.markdown("""
    Analyze historical schedules to detect recurring shift patterns.
    This helps you identify which shift templates to create in Zendesk WFM.
    """)

    col1, col2 = st.columns([2, 1])

    with col1:
        st.markdown("### 📁 Upload Schedule File")
        uploaded_file = st.file_uploader(
            "Choose a CSV file",
            type=['csv'],
            help="CSV must have columns: Agent Name, Date, Start Time, End Time"
        )

        if uploaded_file:
            st.success(f"✅ File uploaded: {uploaded_file.name}")

            # Preview data
            with st.expander("👀 Preview Data"):
                try:
                    df_preview = pd.read_csv(uploaded_file)
                    st.dataframe(df_preview.head(10), use_container_width=True)
                    uploaded_file.seek(0)  # Reset file pointer

                    st.info(f"**Total rows:** {len(df_preview)} | **Columns:** {', '.join(df_preview.columns)}")
                except Exception as e:
                    st.error(f"Error reading file: {e}")

    with col2:
        st.markdown("### ⚙️ Settings")

        tolerance = st.selectbox(
            "Pattern Tolerance",
            [0, 5, 10, 15, 20, 30, 45, 60],
            index=3,
            help="Allow ±N minutes variation when grouping shifts"
        )
        st.caption(f"Shifts within ±{tolerance} min are grouped together")

        min_count = st.number_input(
            "Minimum Pattern Count",
            min_value=1,
            max_value=10,
            value=2,
            help="Minimum occurrences to be considered a pattern"
        )
        st.caption(f"Show patterns appearing {min_count}+ times")

    st.markdown("---")

    if st.button("🚀 Analyze Patterns", use_container_width=True, type="primary"):
        if uploaded_file is None:
            st.error("❌ Please upload a CSV file first!")
        else:
            with st.spinner("Analyzing shift patterns..."):
                try:
                    # Save uploaded file temporarily
                    temp_path = Path("/tmp") / uploaded_file.name
                    with open(temp_path, "wb") as f:
                        f.write(uploaded_file.getbuffer())

                    # Run pattern analysis
                    agent = ShiftPatternAgent(base_path=Path(__file__).parent.parent / "shift-pattern-agent")
                    report_file, patterns = agent.analyze_schedule(
                        str(temp_path),
                        tolerance_minutes=tolerance,
                        min_pattern_count=min_count
                    )

                    # Read the report
                    with open(report_file, 'r', encoding='utf-8') as f:
                        report_content = f.read()

                    # Display success
                    st.markdown('<div class="success-box">✅ Analysis Complete!</div>', unsafe_allow_html=True)

                    # Display key metrics
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Patterns Detected", len(patterns))
                    with col2:
                        if patterns:
                            total_coverage = sum(p['count'] for p in patterns)
                            st.metric("Shifts Covered", total_coverage)
                    with col3:
                        if patterns:
                            coverage_pct = (total_coverage / patterns[0]['count']) * 100 if patterns else 0
                            st.metric("Coverage %", f"{coverage_pct:.1f}%")

                    # Display patterns
                    st.markdown("### 📊 Detected Patterns")
                    for idx, pattern in enumerate(patterns[:10], 1):  # Show top 10
                        with st.expander(f"Template {idx}: {pattern['signature']} ({pattern['percentage']:.1f}% of shifts)"):
                            col1, col2, col3 = st.columns(3)
                            with col1:
                                st.write(f"**Start:** {agent.format_time(pattern['start_time'])}")
                                st.write(f"**End:** {agent.format_time(pattern['end_time'])}")
                            with col2:
                                st.write(f"**Duration:** {pattern['duration']} hours")
                                st.write(f"**Occurrences:** {pattern['count']}")
                            with col3:
                                st.write(f"**Agents:** {pattern['agent_count']}")
                                if len(pattern['agents']) <= 5:
                                    st.write(f"**Names:** {', '.join(pattern['agents'])}")

                    # Download button
                    st.markdown("### 📥 Download Full Report")
                    st.download_button(
                        label="⬇️ Download Analysis Report",
                        data=report_content,
                        file_name=f"pattern-analysis-{datetime.now().strftime('%Y-%m-%d')}.txt",
                        mime="text/plain",
                        use_container_width=True
                    )

                    # Clean up
                    temp_path.unlink(missing_ok=True)

                except Exception as e:
                    st.markdown(f'<div class="error-box">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
                    with st.expander("🔍 Technical Details"):
                        st.code(traceback.format_exc())

# Agent 2: Upload Converter
else:
    st.header("📤 Schedule Upload Converter")
    st.markdown("""
    Convert schedule files into Zendesk WFM import format.
    The output CSV is ready to upload directly into WFM.
    """)

    col1, col2 = st.columns([2, 1])

    with col1:
        st.markdown("### 📁 Upload Schedule File")
        uploaded_file = st.file_uploader(
            "Choose a CSV file",
            type=['csv'],
            help="CSV must have columns: Agent Name, Date, Start Time, End Time, Task"
        )

        if uploaded_file:
            st.success(f"✅ File uploaded: {uploaded_file.name}")

            # Preview data
            with st.expander("👀 Preview Data"):
                try:
                    df_preview = pd.read_csv(uploaded_file)
                    st.dataframe(df_preview.head(10), use_container_width=True)
                    uploaded_file.seek(0)  # Reset file pointer

                    st.info(f"**Total rows:** {len(df_preview)} | **Columns:** {', '.join(df_preview.columns)}")
                except Exception as e:
                    st.error(f"Error reading file: {e}")

    with col2:
        st.markdown("### ⚙️ Settings")

        timezone_options = {
            "+08:00 (Singapore/APAC)": "+08:00",
            "+00:00 (UTC)": "+00:00",
            "+01:00 (CET/Europe)": "+01:00",
            "+02:00 (CEST/Europe Summer)": "+02:00",
            "-05:00 (US Eastern)": "-05:00",
            "-06:00 (US Central)": "-06:00",
            "-07:00 (US Mountain)": "-07:00",
            "-08:00 (US Pacific)": "-08:00",
        }

        timezone_label = st.selectbox(
            "Timezone",
            list(timezone_options.keys()),
            index=0,
            help="Timezone for timestamp formatting"
        )
        timezone = timezone_options[timezone_label]

        st.caption(f"Timestamps will be formatted with {timezone}")

    st.markdown("---")

    # Info about required files
    with st.expander("ℹ️ Required Reference Files"):
        st.info("""
        The agent automatically loads these files from the Input folder:
        - **agent names.csv** - Agent roster with emails (509 agents loaded)
        - **taskFieldKeys.csv** - Task ID mappings (26 tasks loaded)

        These files must be present in the `shift-upload-agent/Input/` folder.
        """)

    if st.button("🚀 Convert Schedule", use_container_width=True, type="primary"):
        if uploaded_file is None:
            st.error("❌ Please upload a CSV file first!")
        else:
            with st.spinner("Converting schedule to WFM format..."):
                try:
                    # Save uploaded file temporarily
                    temp_path = Path("/tmp") / uploaded_file.name
                    with open(temp_path, "wb") as f:
                        f.write(uploaded_file.getbuffer())

                    # Run conversion
                    agent = ShiftUploadAgent(base_path=Path(__file__).parent.parent / "shift-upload-agent")

                    # Capture output for display
                    output_buffer = StringIO()

                    output_file = agent.process_schedule(
                        str(temp_path),
                        timezone=timezone
                    )

                    # Read the output CSV
                    output_df = pd.read_csv(output_file)

                    # Display success
                    st.markdown('<div class="success-box">✅ Conversion Complete!</div>', unsafe_allow_html=True)

                    # Display metrics
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Schedule Entries", len(output_df))
                    with col2:
                        st.metric("Unique Agents", output_df['agentName'].nunique())
                    with col3:
                        st.metric("Timezone", timezone)

                    # Preview output
                    st.markdown("### 👀 Preview Output (First 10 rows)")
                    st.dataframe(output_df.head(10), use_container_width=True)

                    # Download button
                    st.markdown("### 📥 Download WFM Import File")

                    # Convert to CSV for download
                    csv_buffer = StringIO()
                    output_df.to_csv(csv_buffer, index=False)
                    csv_data = csv_buffer.getvalue()

                    st.download_button(
                        label="⬇️ Download WFM Import CSV",
                        data=csv_data,
                        file_name=f"schedule-import-{datetime.now().strftime('%Y-%m-%d')}.csv",
                        mime="text/csv",
                        use_container_width=True
                    )

                    st.markdown('<div class="info-box">✅ This file is ready to import into Zendesk WFM!</div>', unsafe_allow_html=True)

                    # Clean up
                    temp_path.unlink(missing_ok=True)

                except Exception as e:
                    st.markdown(f'<div class="error-box">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
                    with st.expander("🔍 Technical Details"):
                        st.code(traceback.format_exc())

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 2rem;'>
    <p>WFM Scheduling Agents | Built for Zendesk WEM Success Team</p>
    <p>Need help? Check the documentation in the Agents folder</p>
</div>
""", unsafe_allow_html=True)
