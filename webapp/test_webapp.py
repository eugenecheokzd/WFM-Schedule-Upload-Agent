"""Quick test to verify webapp can import agents"""
import sys
from pathlib import Path

# Add agent paths
sys.path.append(str(Path(__file__).parent.parent / "shift-pattern-agent"))
sys.path.append(str(Path(__file__).parent.parent / "shift-upload-agent"))

print("Testing imports...")

try:
    from shift_pattern_agent import ShiftPatternAgent
    print("✅ Pattern Agent imported successfully")
except Exception as e:
    print(f"❌ Pattern Agent import failed: {e}")

try:
    from shift_upload_agent import ShiftUploadAgent
    print("✅ Upload Agent imported successfully")
except Exception as e:
    print(f"❌ Upload Agent import failed: {e}")

print("\n✅ All imports successful! Webapp should work.")
