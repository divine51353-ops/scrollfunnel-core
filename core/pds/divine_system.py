"""
PDS (Personal Divine System) - Integration Layer

The PDS allows each Sovereign Architect to customize the transmutation engine
with their unique:
- Personal frequency signature
- Custom pain → code pattern library
- Mythos and worldview integration
- Voice and linguistic patterns

This makes each transmutation deeply personal and aligned with the architect's
sovereign operating system.
"""

import json
from dataclasses import dataclass, field, asdict
from typing import Dict, List, Optional, Any
from pathlib import Path
from datetime import datetime


@dataclass
class ArchitectProfile:
    """Profile configuration for a Sovereign Architect"""
    name: str
    signature: str  # Unique identifier
    frequency: str = "432Hz"  # Default sovereign frequency
    mythos: str = ""  # Personal worldview/philosophy
    creation_date: str = field(default_factory=lambda: datetime.now().isoformat())

    # Custom pain → code patterns specific to this architect
    custom_patterns: Dict[str, str] = field(default_factory=dict)

    # Power words that resonate with this architect
    power_words: List[str] = field(default_factory=list)

    # Banned words that dilute this architect's power
    banned_words: List[str] = field(default_factory=list)

    # Voice characteristics
    voice_intensity: float = 1.0  # 0.0 (gentle) to 2.0 (maximum gravitas)
    preferred_metaphors: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for serialization"""
        return asdict(self)

    def to_json(self) -> str:
        """Convert to JSON string"""
        return json.dumps(self.to_dict(), indent=2)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'ArchitectProfile':
        """Create ArchitectProfile from dictionary"""
        return cls(**data)

    @classmethod
    def from_json(cls, json_str: str) -> 'ArchitectProfile':
        """Create ArchitectProfile from JSON string"""
        data = json.loads(json_str)
        return cls.from_dict(data)


class PersonalDivineSystem:
    """
    The PDS manages sovereign architect profiles and personalizes
    all transmutations to match the architect's unique frequency.
    """

    def __init__(self, profile_dir: Optional[Path] = None):
        """
        Initialize the Personal Divine System.

        Args:
            profile_dir: Directory where architect profiles are stored
        """
        self.profile_dir = profile_dir or Path.home() / ".scrollfunnel" / "profiles"
        self.profile_dir.mkdir(parents=True, exist_ok=True)
        self.current_profile: Optional[ArchitectProfile] = None

        print(f"[PDS] - Personal Divine System initialized")
        print(f"[PDS] - Profile directory: {self.profile_dir}")

    def create_profile(
        self,
        name: str,
        signature: str,
        mythos: str = "",
        custom_patterns: Optional[Dict[str, str]] = None,
        power_words: Optional[List[str]] = None,
        banned_words: Optional[List[str]] = None,
        voice_intensity: float = 1.0,
        preferred_metaphors: Optional[List[str]] = None
    ) -> ArchitectProfile:
        """
        Create a new Sovereign Architect profile.

        Args:
            name: The architect's name
            signature: Unique signature/identifier
            mythos: Personal philosophy and worldview
            custom_patterns: Custom pain → code patterns
            power_words: Words that carry power for this architect
            banned_words: Words to avoid in outputs
            voice_intensity: Voice intensity level (0.0-2.0)
            preferred_metaphors: Metaphors that resonate with architect

        Returns:
            ArchitectProfile: The created profile
        """
        profile = ArchitectProfile(
            name=name,
            signature=signature,
            mythos=mythos,
            custom_patterns=custom_patterns or {},
            power_words=power_words or [],
            banned_words=banned_words or [],
            voice_intensity=voice_intensity,
            preferred_metaphors=preferred_metaphors or []
        )

        # Save profile
        self.save_profile(profile)
        self.current_profile = profile

        print(f"\n[PDS] - Profile created for '{name}' ({signature})")
        print(f"[PDS] - Frequency: {profile.frequency}")
        print(f"[PDS] - Voice Intensity: {profile.voice_intensity}")

        return profile

    def save_profile(self, profile: ArchitectProfile) -> None:
        """
        Save an architect profile to disk.

        Args:
            profile: The profile to save
        """
        profile_path = self.profile_dir / f"{profile.signature}.json"
        with open(profile_path, 'w') as f:
            f.write(profile.to_json())
        print(f"[PDS] - Profile saved: {profile_path}")

    def load_profile(self, signature: str) -> ArchitectProfile:
        """
        Load an architect profile from disk.

        Args:
            signature: The architect's signature

        Returns:
            ArchitectProfile: The loaded profile

        Raises:
            FileNotFoundError: If profile doesn't exist
        """
        profile_path = self.profile_dir / f"{signature}.json"
        if not profile_path.exists():
            raise FileNotFoundError(f"Profile not found: {signature}")

        with open(profile_path, 'r') as f:
            json_str = f.read()

        profile = ArchitectProfile.from_json(json_str)
        self.current_profile = profile

        print(f"[PDS] - Profile loaded: '{profile.name}' ({profile.signature})")
        return profile

    def list_profiles(self) -> List[str]:
        """
        List all available architect profiles.

        Returns:
            List of profile signatures
        """
        profiles = []
        for profile_file in self.profile_dir.glob("*.json"):
            signature = profile_file.stem
            profiles.append(signature)
        return profiles

    def add_custom_pattern(self, pain_keyword: str, extracted_code: str) -> None:
        """
        Add a custom pain → code pattern to current profile.

        Args:
            pain_keyword: Keyword that identifies this pain type
            extracted_code: The code to extract when this pain is detected

        Raises:
            RuntimeError: If no profile is loaded
        """
        if not self.current_profile:
            raise RuntimeError("No profile loaded. Load or create a profile first.")

        self.current_profile.custom_patterns[pain_keyword] = extracted_code
        self.save_profile(self.current_profile)

        print(f"[PDS] - Custom pattern added: '{pain_keyword}' → '{extracted_code}'")

    def add_power_word(self, word: str) -> None:
        """
        Add a power word to the current profile.

        Args:
            word: The power word to add
        """
        if not self.current_profile:
            raise RuntimeError("No profile loaded.")

        if word not in self.current_profile.power_words:
            self.current_profile.power_words.append(word)
            self.save_profile(self.current_profile)
            print(f"[PDS] - Power word added: '{word}'")

    def add_banned_word(self, word: str) -> None:
        """
        Add a banned word to the current profile.

        Args:
            word: The word to ban
        """
        if not self.current_profile:
            raise RuntimeError("No profile loaded.")

        if word not in self.current_profile.banned_words:
            self.current_profile.banned_words.append(word)
            self.save_profile(self.current_profile)
            print(f"[PDS] - Banned word added: '{word}'")

    def personalize_extraction(self, pain: str, default_code: str) -> str:
        """
        Personalize code extraction using current profile's custom patterns.

        Args:
            pain: The raw pain input
            default_code: The default extracted code

        Returns:
            str: Personalized extracted code
        """
        if not self.current_profile:
            return default_code

        # Check custom patterns first
        pain_lower = pain.lower()
        for pattern_key, code in self.current_profile.custom_patterns.items():
            if pattern_key.lower() in pain_lower:
                print(f"[PDS] - Custom pattern matched: '{pattern_key}'")
                return code

        # If no custom pattern, enhance default code with power words
        enhanced_code = default_code
        if self.current_profile.power_words:
            # No modification needed - architect's patterns take precedence
            pass

        return enhanced_code

    def apply_voice_intensity(self, text: str) -> str:
        """
        Apply voice intensity to output text.

        Args:
            text: Input text

        Returns:
            str: Text with voice intensity applied
        """
        if not self.current_profile:
            return text

        intensity = self.current_profile.voice_intensity

        if intensity < 0.5:
            # Gentle voice - soften declarations
            return text.replace("DECREE:", "Observation:").replace("SOVEREIGN", "Personal")
        elif intensity > 1.5:
            # Maximum gravitas - amplify power
            if not text.startswith("SOVEREIGN DECREE:"):
                return f"SOVEREIGN DECREE: {text}"
            return text
        else:
            # Default intensity
            return text

    def get_profile_summary(self) -> str:
        """
        Get a summary of the current profile.

        Returns:
            str: Formatted profile summary
        """
        if not self.current_profile:
            return "[PDS] - No profile loaded"

        profile = self.current_profile
        summary = f"""
╔══════════════════════════════════════════════════════════════════════╗
║                    SOVEREIGN ARCHITECT PROFILE                        ║
╠══════════════════════════════════════════════════════════════════════╣
║ Name: {profile.name:<60} ║
║ Signature: {profile.signature:<55} ║
║ Frequency: {profile.frequency:<55} ║
║ Voice Intensity: {profile.voice_intensity:<50} ║
║ Custom Patterns: {len(profile.custom_patterns):<50} ║
║ Power Words: {len(profile.power_words):<55} ║
║ Created: {profile.creation_date[:19]:<55} ║
╠══════════════════════════════════════════════════════════════════════╣
║ MYTHOS:                                                               ║
║ {profile.mythos[:68]:<68} ║
╚══════════════════════════════════════════════════════════════════════╝
"""
        return summary


# Singleton instance
_pds_instance: Optional[PersonalDivineSystem] = None


def get_pds(profile_dir: Optional[Path] = None) -> PersonalDivineSystem:
    """
    Get or create the PDS singleton instance.

    Args:
        profile_dir: Optional profile directory (only used on first call)

    Returns:
        PersonalDivineSystem: The singleton instance
    """
    global _pds_instance
    if _pds_instance is None:
        _pds_instance = PersonalDivineSystem(profile_dir)
    return _pds_instance
