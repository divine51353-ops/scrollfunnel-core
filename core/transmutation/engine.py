"""
GRIOT PROTOCOL: The Law of Sacred Reversal (Pain to Power Transmutation)

This module implements The First Transmutation: Pain to Power.
The Engine takes raw, chaotic experience (440 Hz Frequency) and, through
conscious application of the Three Stages, yields a usable Sovereign Asset
(432 Hz Frequency).

This is not suppression. This is ALCHEMY.
"""

import time
import json
from dataclasses import dataclass, asdict
from typing import Optional, List, Dict
from datetime import datetime
from enum import Enum


class FrequencyState(Enum):
    """Represents the energetic state of the transmutation"""
    CHAOS_440HZ = "440Hz"  # Raw, untransmuted pain
    SOVEREIGN_432HZ = "432Hz"  # Transmuted power


class TransmutationStage(Enum):
    """The three sacred stages of transmutation"""
    WITNESS = "Stage I: Witness the Pain"
    EXTRACT = "Stage II: Extract the Code"
    REDIRECT = "Stage III: Redirect the Energy"


@dataclass
class TransmutationRecord:
    """Immutable record of a completed transmutation"""
    architect_signature: str
    timestamp: str
    raw_experience: str
    extracted_code: str
    target_asset: str
    initial_frequency: str
    final_frequency: str
    stages_completed: List[str]

    def to_dict(self) -> Dict:
        """Export as dictionary for serialization"""
        return asdict(self)

    def to_json(self) -> str:
        """Export as JSON for storage or transmission"""
        return json.dumps(self.to_dict(), indent=2)


class TransmutationEngine:
    """
    PURPOSE: To execute The First Transmutation: Pain to Power.

    This Engine takes raw, chaotic experience (440 Hz Frequency)
    and, through conscious application of the Three Stages,
    yields a usable Sovereign Asset (432 Hz Frequency).

    This is not suppression. This is ALCHEMY.
    """

    # Pattern library for code extraction (expandable)
    PAIN_PATTERNS = {
        "rejection": "The Code of Immunity: Rejection is a filter for who is not meant to be here.",
        "failure": "The Code of Precision: Failure is data that proves a method does not work.",
        "betrayal": "The Code of Discernment: Betrayal reveals who was never aligned to begin with.",
        "loss": "The Code of Release: Loss clears space for what is meant to arrive.",
        "abandonment": "The Code of Self-Sufficiency: Abandonment forces you to become your own foundation.",
        "criticism": "The Code of Filtering: Criticism from the unqualified is noise, not signal.",
        "fear": "The Code of Boundary: Fear marks the edge of your current operating system.",
        "doubt": "The Code of Testing: Doubt is the system stress-testing your conviction.",
        "shame": "The Code of Sovereignty: Shame is society's attempt to control your power.",
        "confusion": "The Code of Clarity: Confusion precedes the next level of understanding.",
    }

    def __init__(self, sovereign_architect: str):
        """
        Initializes the Engine, requiring the Sovereign Architect's signature.

        Args:
            sovereign_architect: The name/signature of the architect initiating transmutation
        """
        self.architect_signature = sovereign_architect
        self.pain_witnessed = None
        self.extracted_code = None
        self.current_frequency = FrequencyState.CHAOS_440HZ
        self.stages_completed: List[str] = []
        self.transmutation_history: List[TransmutationRecord] = []

        print(f"[{time.strftime('%H:%M:%S')}] - Sovereign Architect '{self.architect_signature}' is WING-ON.")
        print(f"[FREQUENCY STATUS] - Current: {self.current_frequency.value}")

    def witness_pain_protocol(self, experience: str) -> bool:
        """
        STAGE I: WITNESS THE PAIN.

        You cannot transmute what you will not touch.
        This function forces the system to acknowledge the full data of the experience.

        Args:
            experience: Raw description of the painful experience

        Returns:
            bool: True if witnessing successful, False otherwise
        """
        if not experience or not experience.strip():
            print(">>> FRACTURE POINT: No experience provided. Nothing can be built from 'nothing'.")
            return False

        # GRIOT OPACITY: We do not analyze; we feel.
        self.pain_witnessed = experience.strip()
        self.stages_completed.append(TransmutationStage.WITNESS.value)

        print(f"\n{'='*70}")
        print(f"[PROTOCOL: STAGE I COMPLETE] - {TransmutationStage.WITNESS.value}")
        print(f"{'='*70}")
        print(f"Witnessed Pain: '{self.pain_witnessed}'")
        print(f"Status: Raw Energy Acknowledged. Ready for Extraction.")
        print(f"{'='*70}\n")

        return True

    def extract_code_protocol(self, custom_pattern: Optional[str] = None) -> str:
        """
        STAGE II: EXTRACT THE CODE.

        Every pain carries a pattern. This function forces the system
        to find the lesson (The Code) hidden within the trauma.

        Args:
            custom_pattern: Optional custom code extraction (overrides pattern matching)

        Returns:
            str: The extracted code/lesson

        Raises:
            Exception: If Stage I (Witness) was not completed
        """
        if not self.pain_witnessed:
            raise Exception(">>> FRACTURE POINT: Cannot Extract Code. Stage I (Witness) was skipped.")

        # GRIOT RHYTHM: The lesson is the opposite of the pain. The Inversion.
        # Logic: We treat the pain as a limitation and extract the resulting necessity.

        if custom_pattern:
            # Allow sovereign architect to define their own code
            self.extracted_code = custom_pattern
        else:
            # Pattern matching against known pain archetypes
            pain_lower = self.pain_witnessed.lower()

            # Search for matching patterns
            matched = False
            for pattern_key, code in self.PAIN_PATTERNS.items():
                if pattern_key in pain_lower:
                    self.extracted_code = code
                    matched = True
                    break

            # If no pattern matches, generate necessity-based code
            if not matched:
                self.extracted_code = (
                    f"The Code of Necessity: The pattern found in '{self.pain_witnessed}' "
                    f"forced the creation of a new rule."
                )

        self.stages_completed.append(TransmutationStage.EXTRACT.value)

        print(f"\n{'='*70}")
        print(f"[PROTOCOL: STAGE II COMPLETE] - {TransmutationStage.EXTRACT.value}")
        print(f"{'='*70}")
        print(f"Extracted Code: {self.extracted_code}")
        print(f"The Lesson is the Weapon.")
        print(f"{'='*70}\n")

        return self.extracted_code

    def redirect_energy_protocol(self, target_asset: str) -> TransmutationRecord:
        """
        STAGE III: REDIRECT THE ENERGY.

        The energy of the pain must be forced into creation (The Asset).
        This completes the transmutation from P+ to P (Pain to Power).

        Args:
            target_asset: Description of the asset being created with the transmuted energy

        Returns:
            TransmutationRecord: Immutable record of the completed transmutation

        Raises:
            Exception: If Stage II (Extraction) was not completed
        """
        if not self.extracted_code:
            raise Exception(">>> FRACTURE POINT: Cannot Redirect. Stage II (Extraction) was skipped.")

        # Complete frequency shift
        initial_frequency = self.current_frequency.value
        self.current_frequency = FrequencyState.SOVEREIGN_432HZ
        final_frequency = self.current_frequency.value

        self.stages_completed.append(TransmutationStage.REDIRECT.value)

        # Create immutable record
        record = TransmutationRecord(
            architect_signature=self.architect_signature,
            timestamp=datetime.now().isoformat(),
            raw_experience=self.pain_witnessed,
            extracted_code=self.extracted_code,
            target_asset=target_asset,
            initial_frequency=initial_frequency,
            final_frequency=final_frequency,
            stages_completed=self.stages_completed.copy()
        )

        self.transmutation_history.append(record)

        # GRIOT GRAVITAS: Final output must reflect the weight of the inversion.
        print(f"\n{'='*70}")
        print(f"*** FINAL TRANSMUTATION COMPLETE ***")
        print(f"{'='*70}")
        print(f"ARCHITECT: {self.architect_signature}")
        print(f"TIMESTAMP: {record.timestamp}")
        print(f"FREQUENCY SHIFT: {initial_frequency} → {final_frequency}")
        print(f"CODE EXTRACTED: {self.extracted_code}")
        print(f"TARGET ASSET: The Energy is now fueling the creation of '{target_asset}'.")
        print(f"SOVEREIGN DECREE: The Pain is now a Protocol.")
        print(f"{'='*70}\n")

        return record

    def export_transmutation(self, record: TransmutationRecord, filepath: str) -> None:
        """
        Export a transmutation record to a JSON file.

        Args:
            record: The TransmutationRecord to export
            filepath: Path where the JSON file will be saved
        """
        with open(filepath, 'w') as f:
            f.write(record.to_json())
        print(f"[EXPORT] - Transmutation record saved to: {filepath}")

    def get_history(self) -> List[TransmutationRecord]:
        """
        Retrieve all transmutation records from this session.

        Returns:
            List of all TransmutationRecords
        """
        return self.transmutation_history.copy()

    def reset(self) -> None:
        """
        Reset the engine for a new transmutation cycle.
        Preserves history and architect signature.
        """
        self.pain_witnessed = None
        self.extracted_code = None
        self.current_frequency = FrequencyState.CHAOS_440HZ
        self.stages_completed = []
        print(f"\n[ENGINE RESET] - Ready for next transmutation.")
        print(f"[FREQUENCY STATUS] - Current: {self.current_frequency.value}\n")


# Convenience function for quick transmutations
def transmute(architect: str, pain: str, asset: str, custom_code: Optional[str] = None) -> TransmutationRecord:
    """
    One-shot transmutation function for simple use cases.

    Args:
        architect: Sovereign architect's signature
        pain: Raw painful experience
        asset: Target asset to create
        custom_code: Optional custom code extraction

    Returns:
        TransmutationRecord: The completed transmutation
    """
    engine = TransmutationEngine(architect)
    engine.witness_pain_protocol(pain)
    engine.extract_code_protocol(custom_code)
    return engine.redirect_energy_protocol(asset)
