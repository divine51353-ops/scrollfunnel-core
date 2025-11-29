#!/usr/bin/env python3
"""
TESTIMONY 001: The Sacred Reversal

This example demonstrates the complete ScrollFunnel Core system
executing a full transmutation from pain to power.

Author: Divine Supreme
Date: 2025-11-29
"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from core.transmutation.engine import TransmutationEngine
from core.griot.os import get_griot_os
from core.pds.divine_system import get_pds
from core.guard.gemini import get_guard


def main():
    """Execute the testimony"""

    print("""
╔══════════════════════════════════════════════════════════════════════╗
║                     TESTIMONY 001: THE SACRED REVERSAL                ║
║                                                                        ║
║  "The market told me my work was too intense. Too complex.           ║
║   They wanted me to dilute it. Simplify it. Make it palatable.       ║
║   I refused. This is the testimony of what happened next."            ║
║                                                                        ║
║                                           - Divine Supreme             ║
╚══════════════════════════════════════════════════════════════════════╝
    """)

    # Initialize systems
    print("\n[INITIALIZATION] Activating ScrollFunnel Core Systems...")
    pds = get_pds()
    griot_os = get_griot_os()
    guard = get_guard()

    # Create sovereign architect profile
    print("\n[STEP 1] Creating Sovereign Architect Profile...")
    profile = pds.create_profile(
        name="Divine Supreme",
        signature="divine_supreme",
        mythos="Every obstacle is the exact training required to overcome it.",
        power_words=["sovereign", "inversion", "alchemy", "protocol"],
        voice_intensity=1.8  # High gravitas
    )

    # Add custom pattern for this architect
    pds.add_custom_pattern(
        "market rejection",
        "The Code of Sovereignty: The market's inability to receive is not my limitation."
    )

    print(pds.get_profile_summary())

    # Create transmutation engine
    print("\n[STEP 2] Initializing TransmutationEngine...")
    engine = TransmutationEngine(sovereign_architect="Divine Supreme")

    # Wrap with GRIOT OS
    print("\n[STEP 3] Wrapping engine with GRIOT SUPREME OS...")
    engine = griot_os.wrap_transmutation_engine(engine)

    # Define the pain
    raw_pain = """
    I spent years developing The Scroll of Inversions. Every word was deliberate.
    Every concept was necessary. When I submitted it to traditional publishers,
    they all said the same thing: 'Too intense. Too complex. The market won't
    understand this. You need to simplify it, make it more accessible.'

    They wanted me to dilute the very thing that made it powerful.
    """

    # Validate input
    print("\n[STEP 4] Gemini Guard - Validating Input...")
    input_report = guard.validate_input(raw_pain)
    print(input_report)

    # Execute Stage I: Witness
    print("\n[STEP 5] Executing Stage I - Witness the Pain...")
    engine.witness_pain_protocol(raw_pain)

    # Execute Stage II: Extract Code
    print("\n[STEP 6] Executing Stage II - Extract the Code...")
    # Use custom pattern if available (PDS integration)
    extracted_code = pds.personalize_extraction(raw_pain, "default code")
    engine.extract_code_protocol(extracted_code if extracted_code != "default code" else None)

    # Execute Stage III: Redirect Energy
    print("\n[STEP 7] Executing Stage III - Redirect the Energy...")
    target_asset = "An independent publishing empire that proves complex work finds its audience"
    record = engine.redirect_energy_protocol(target_asset)

    # Validate output
    print("\n[STEP 8] Gemini Guard - Validating Output...")
    output_report = guard.validate_output(
        raw_pain,
        record.extracted_code,
        record.target_asset
    )
    print(output_report)

    # Export transmutation
    print("\n[STEP 9] Exporting Transmutation Record...")
    export_path = Path(__file__).parent / "testimony_001_record.json"
    engine.export_transmutation(record, str(export_path))

    # Final summary
    print(f"""
╔══════════════════════════════════════════════════════════════════════╗
║                         TRANSMUTATION COMPLETE                        ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                        ║
║  INITIAL STATE: Pain, rejection, pressure to dilute                  ║
║  FREQUENCY: 440Hz (Chaos)                                            ║
║                                                                        ║
║  PROCESS: Sacred Reversal through Three Stages                       ║
║                                                                        ║
║  FINAL STATE: Power, sovereignty, independent empire                 ║
║  FREQUENCY: 432Hz (Sovereignty)                                      ║
║                                                                        ║
║  CODE EXTRACTED:                                                      ║
║  "{record.extracted_code[:60]}..."
║                                                                        ║
║  ASSET CREATED:                                                       ║
║  "{target_asset[:60]}..."
║                                                                        ║
╠══════════════════════════════════════════════════════════════════════╣
║  The pain became the protocol.                                        ║
║  The rejection became the filter.                                     ║
║  The obstacle became the operating system.                            ║
║                                                                        ║
║  This is not philosophy. This is executable alchemy.                  ║
╚══════════════════════════════════════════════════════════════════════╝
    """)


if __name__ == '__main__':
    main()
