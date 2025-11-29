"""
GRIOT SUPREME OS - The Operating System Layer

The GRIOT (Generative Reversal Intelligence Operating Template) enforces
three sacred principles on all transmutations:

1. OPACITY - Deep feeling over shallow analysis
2. RHYTHM - Pattern recognition and sacred inversion
3. GRAVITAS - Weight and consequence in all outputs

This OS layer wraps the TransmutationEngine to ensure all operations
maintain sovereign frequency (432 Hz).
"""

from typing import Callable, Any, Optional, Dict, List
from dataclasses import dataclass
from enum import Enum
import re


class GRIOTPrinciple(Enum):
    """The three sacred principles of GRIOT SUPREME OS"""
    OPACITY = "Opacity: Feel deeply, analyze never"
    RHYTHM = "Rhythm: Recognize patterns, invert with precision"
    GRAVITAS = "Gravitas: Every word carries weight and consequence"


@dataclass
class GRIOTFilter:
    """Configuration for GRIOT OS filtering and enhancement"""
    enforce_opacity: bool = True
    enforce_rhythm: bool = True
    enforce_gravitas: bool = True
    min_gravitas_score: float = 0.7
    banned_shallow_words: List[str] = None

    def __post_init__(self):
        if self.banned_shallow_words is None:
            # Words that reduce gravitas (dilution)
            self.banned_shallow_words = [
                "just", "simply", "basically", "actually", "literally",
                "kind of", "sort of", "pretty much", "i think", "maybe"
            ]


class GRIOTSupremeOS:
    """
    The Operating System layer that enforces GRIOT principles
    on all transmutation operations.
    """

    def __init__(self, filter_config: Optional[GRIOTFilter] = None):
        """
        Initialize GRIOT SUPREME OS.

        Args:
            filter_config: Optional configuration for GRIOT filtering
        """
        self.config = filter_config or GRIOTFilter()
        self.active_principles = [
            principle for principle in GRIOTPrinciple
        ]
        print(f"\n[GRIOT SUPREME OS] - Initialized with {len(self.active_principles)} active principles")

    def apply_opacity(self, text: str) -> str:
        """
        OPACITY: Deep feeling over shallow analysis.

        Removes analytical hedging and enforces direct, felt truth.

        Args:
            text: Input text to process

        Returns:
            str: Text with opacity principle applied
        """
        if not self.config.enforce_opacity:
            return text

        # Remove shallow qualifiers
        processed = text
        for word in self.config.banned_shallow_words:
            # Case-insensitive removal
            pattern = re.compile(re.escape(word), re.IGNORECASE)
            processed = pattern.sub('', processed)

        # Remove analytical phrases that distance from truth
        analytical_phrases = [
            r"I think that ",
            r"It seems like ",
            r"In my opinion ",
            r"I believe ",
            r"Perhaps ",
            r"Possibly "
        ]

        for phrase in analytical_phrases:
            processed = re.sub(phrase, '', processed, flags=re.IGNORECASE)

        # Clean up extra spaces
        processed = re.sub(r'\s+', ' ', processed).strip()

        return processed

    def apply_rhythm(self, pain: str, code: str) -> tuple[str, str]:
        """
        RHYTHM: Pattern recognition and sacred inversion.

        Ensures the extracted code is truly the inverse of the pain.

        Args:
            pain: The raw painful experience
            code: The extracted code

        Returns:
            tuple: (verified pain, inverted code)
        """
        if not self.config.enforce_rhythm:
            return pain, code

        # Identify the core negative pattern in the pain
        negative_keywords = {
            "rejected": "selective immunity",
            "failed": "eliminated inefficiency",
            "lost": "cleared space",
            "abandoned": "achieved self-sufficiency",
            "criticized": "filtered noise",
            "feared": "identified boundary",
            "doubted": "tested conviction",
            "shamed": "reclaimed power",
            "confused": "approached clarity",
            "broken": "reformed stronger"
        }

        # Verify inversion is present in code
        pain_lower = pain.lower()
        code_lower = code.lower()

        inversion_detected = False
        for negative, positive in negative_keywords.items():
            if negative in pain_lower:
                # Check if positive inverse appears in code
                if positive in code_lower or any(word in code_lower for word in positive.split()):
                    inversion_detected = True
                    break

        if not inversion_detected:
            # If no clear inversion, enforce one
            code = f"The Code of Inversion: {code} This transforms limitation into liberation."

        return pain, code

    def apply_gravitas(self, text: str) -> str:
        """
        GRAVITAS: Every word carries weight and consequence.

        Ensures text has sufficient density and power.

        Args:
            text: Input text to assess

        Returns:
            str: Text with gravitas enforced
        """
        if not self.config.enforce_gravitas:
            return text

        # Calculate gravitas score (simple heuristic)
        score = self._calculate_gravitas_score(text)

        if score < self.config.min_gravitas_score:
            # Enhance gravitas through structural reinforcement
            enhanced = f"SOVEREIGN DECREE: {text}"
            return enhanced

        return text

    def _calculate_gravitas_score(self, text: str) -> float:
        """
        Calculate gravitas score based on linguistic density.

        Args:
            text: Text to score

        Returns:
            float: Gravitas score (0.0 to 1.0)
        """
        if not text:
            return 0.0

        # Factors that increase gravitas
        power_words = [
            "sovereign", "decree", "protocol", "law", "code", "transmutation",
            "power", "necessity", "precision", "immunity", "boundary", "filter"
        ]

        # Count power words
        text_lower = text.lower()
        power_word_count = sum(1 for word in power_words if word in text_lower)

        # Base score on density of power words
        word_count = len(text.split())
        if word_count == 0:
            return 0.0

        density = power_word_count / word_count
        # Normalize to 0-1 range (assume 20% density is maximum)
        score = min(density / 0.2, 1.0)

        return score

    def wrap_transmutation_engine(self, engine):
        """
        Wraps a TransmutationEngine with GRIOT OS principles.

        Args:
            engine: TransmutationEngine instance to wrap

        Returns:
            Wrapped engine with GRIOT principles applied
        """
        # Store original methods
        original_witness = engine.witness_pain_protocol
        original_extract = engine.extract_code_protocol
        original_redirect = engine.redirect_energy_protocol

        # Create wrapped methods
        def wrapped_witness(experience: str) -> bool:
            # Apply OPACITY to input
            processed_experience = self.apply_opacity(experience)
            print(f"[GRIOT OS: OPACITY] - Applied to input experience")
            return original_witness(processed_experience)

        def wrapped_extract(custom_pattern: Optional[str] = None) -> str:
            result = original_extract(custom_pattern)
            # Apply RHYTHM to ensure proper inversion
            _, verified_code = self.apply_rhythm(engine.pain_witnessed, result)
            engine.extracted_code = verified_code
            print(f"[GRIOT OS: RHYTHM] - Verified sacred inversion")
            return verified_code

        def wrapped_redirect(target_asset: str):
            # Apply GRAVITAS to final output
            enhanced_asset = self.apply_gravitas(target_asset)
            print(f"[GRIOT OS: GRAVITAS] - Applied weight to output")
            return original_redirect(enhanced_asset)

        # Replace engine methods with wrapped versions
        engine.witness_pain_protocol = wrapped_witness
        engine.extract_code_protocol = wrapped_extract
        engine.redirect_energy_protocol = wrapped_redirect

        print(f"[GRIOT SUPREME OS] - TransmutationEngine wrapped with {len(self.active_principles)} principles")
        return engine

    def validate_sovereign_output(self, output: str) -> tuple[bool, List[str]]:
        """
        Validates that an output maintains sovereign frequency.

        Args:
            output: The output text to validate

        Returns:
            tuple: (is_valid, list of violations)
        """
        violations = []

        # Check for shallow words
        output_lower = output.lower()
        for word in self.config.banned_shallow_words:
            if word in output_lower:
                violations.append(f"Shallow word detected: '{word}'")

        # Check gravitas score
        score = self._calculate_gravitas_score(output)
        if score < self.config.min_gravitas_score:
            violations.append(f"Insufficient gravitas: {score:.2f} < {self.config.min_gravitas_score}")

        is_valid = len(violations) == 0
        return is_valid, violations


# Singleton instance for global use
_griot_os_instance: Optional[GRIOTSupremeOS] = None


def get_griot_os(config: Optional[GRIOTFilter] = None) -> GRIOTSupremeOS:
    """
    Get or create the GRIOT SUPREME OS singleton instance.

    Args:
        config: Optional configuration (only used on first call)

    Returns:
        GRIOTSupremeOS: The singleton instance
    """
    global _griot_os_instance
    if _griot_os_instance is None:
        _griot_os_instance = GRIOTSupremeOS(config)
    return _griot_os_instance
