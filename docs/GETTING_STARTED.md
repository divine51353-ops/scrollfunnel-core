# Getting Started with ScrollFunnel Core

This guide will take you from installation to your first transmutation in under 10 minutes.

## Prerequisites

- **Python 3.9+** (Check with `python3 --version`)
- **macOS, Linux, or WSL** (Native Windows support coming soon)
- **Terminal access**

## Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/divine51353-ops/scrollfunnel-core.git
cd scrollfunnel-core
```

### Step 2: Verify Installation

```bash
# Check Python version
python3 --version

# Test the CLI
python3 cli/architect.py --help
```

You should see the CLI help menu. No additional dependencies required - ScrollFunnel Core is pure Python.

## Your First Transmutation

### Quick Start (30 seconds)

Run a one-shot transmutation right now:

```bash
python3 cli/architect.py quick \
  "I fear my work will be rejected" \
  "A filter that finds my true audience"
```

You'll see:
1. The pain being witnessed
2. The code being extracted
3. The energy being redirected to your target asset

**That's it.** You just completed your first transmutation.

## Creating Your Sovereign Profile

For deeper personalization, create your architect profile:

```bash
python3 cli/architect.py profile create <your_signature> "<Your Name>"
```

Example:

```bash
python3 cli/architect.py profile create divine_supreme "Divine Supreme"
```

You'll be prompted for:
- **Mythos**: Your personal philosophy (e.g., "Every obstacle is training")
- **Voice Intensity**: 0.0 (gentle) to 2.0 (maximum gravitas)

## Running a Full Transmutation

Now use your profile for a complete transmutation with all features:

```bash
python3 cli/architect.py transmute \
  --profile divine_supreme \
  --griot \
  --validate \
  --export my-first-transmutation.json \
  "The painful experience you want to transmute" \
  "The asset you want to create with that energy"
```

**Flags explained:**
- `--profile`: Use your PDS profile for personalization
- `--griot`: Apply GRIOT SUPREME OS principles (Opacity, Rhythm, Gravitas)
- `--validate`: Run Gemini Guard validation to ensure sovereign frequency
- `--export`: Save the transmutation record to a JSON file

## Running the Example Testimony

See the full system in action:

```bash
python3 examples/testimony_001.py
```

This demonstrates:
- Profile creation
- GRIOT OS wrapping
- Gemini Guard validation
- Custom pattern matching
- Complete transmutation flow

## Using the Python API

For integration into your own projects:

```python
# Add to your Python path
import sys
from pathlib import Path
sys.path.insert(0, '/path/to/scrollfunnel-core')

from core.transmutation.engine import transmute

# One-shot transmutation
record = transmute(
    architect="Your Name",
    pain="Your painful experience",
    asset="Your target asset"
)

print(f"Code: {record.extracted_code}")
print(f"Frequency: {record.final_frequency}")
```

### Advanced API Usage

```python
from core.transmutation.engine import TransmutationEngine
from core.griot.os import get_griot_os
from core.pds.divine_system import get_pds
from core.guard.gemini import get_guard

# Initialize systems
pds = get_pds()
griot_os = get_griot_os()
guard = get_guard()

# Create/load profile
profile = pds.create_profile(
    name="Your Name",
    signature="your_sig",
    mythos="Your philosophy",
    voice_intensity=1.5
)

# Create engine
engine = TransmutationEngine("Your Name")
engine = griot_os.wrap_transmutation_engine(engine)

# Execute transmutation
engine.witness_pain_protocol("Your pain")
engine.extract_code_protocol()
record = engine.redirect_energy_protocol("Your asset")

# Validate
report = guard.validate_output(
    "Your pain",
    record.extracted_code,
    record.target_asset
)
print(report)
```

## Understanding Your Output

After a transmutation, you'll see:

### Transmutation Record
Contains:
- `architect_signature`: Who performed the transmutation
- `timestamp`: When it occurred
- `raw_experience`: Original pain
- `extracted_code`: The lesson/protocol extracted
- `target_asset`: What you're creating
- `initial_frequency`: 440Hz (chaos)
- `final_frequency`: 432Hz (sovereignty)
- `stages_completed`: All three stages

### Gemini Guard Report
Shows:
- `passed`: Whether validation succeeded
- `frequency_score`: 0.0 to 1.0 (aim for 0.7+)
- `violations`: Any detected issues
- `recommendations`: How to improve

## Adding Custom Patterns

Teach the system your personal pain → code patterns:

```bash
python3 cli/architect.py profile add-pattern
```

Then enter:
- **Pain keyword**: (e.g., "imposter syndrome")
- **Extracted code**: (e.g., "The Code of Mastery: Doubt indicates growing beyond current skill level")

Now whenever you transmute an experience containing "imposter syndrome", the system will use your custom code.

## Next Steps

1. **Run 3-5 transmutations** on real experiences you've had
2. **Build your custom pattern library** for recurring pain types
3. **Experiment with voice intensity** to match your sovereign frequency
4. **Export your transmutations** and track your asset creation
5. **Read the GRIOT Protocols** to deepen your practice

## Common Issues

### "No module named 'core'"
Make sure you're running from the `scrollfunnel-core` directory, or adjust your Python path.

### Validation Fails
This means the output contains dilution or chaos markers. Use `--force` to override, or refine your input to be more direct and sovereign.

### Profile Not Found
List available profiles: `python3 cli/architect.py profile list`

## Philosophy Reminder

> "You cannot transmute what you will not touch."

The system requires honest witnessing of pain. Don't minimize it. Don't intellectualize it. Feel it, acknowledge it, then execute the transmutation.

The pain becomes the protocol.

---

**Next**: [GRIOT Protocols](GRIOT_PROTOCOLS.md) - Deep dive into the methodology
