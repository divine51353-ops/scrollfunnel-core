#!/usr/bin/env python3
"""
ScrollFunnel Core CLI - Sovereign Architect Interface

This CLI provides sovereign architects with a command-line interface
to the TransmutationEngine, GRIOT SUPREME OS, PDS, and Gemini Guard.

Usage:
    python architect.py transmute "pain description" "target asset"
    python architect.py profile create <signature> <name>
    python architect.py profile load <signature>
    python architect.py validate <transmutation_file>
    python architect.py history
"""

import sys
import argparse
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from core.transmutation.engine import TransmutationEngine, transmute
from core.griot.os import GRIOTSupremeOS, get_griot_os
from core.pds.divine_system import PersonalDivineSystem, get_pds
from core.guard.gemini import GeminiGuard, get_guard


class ArchitectCLI:
    """Main CLI interface for sovereign architects"""

    def __init__(self):
        self.pds = get_pds()
        self.griot_os = get_griot_os()
        self.guard = get_guard()

    def transmute_command(self, args):
        """Execute a transmutation"""
        print("\n" + "="*70)
        print("SCROLLFUNNEL CORE - TRANSMUTATION ENGINE")
        print("="*70 + "\n")

        # Load or create architect profile
        if args.profile:
            try:
                profile = self.pds.load_profile(args.profile)
                architect_sig = profile.signature
            except FileNotFoundError:
                print(f"[WARNING] Profile '{args.profile}' not found. Using default.")
                architect_sig = args.profile
        else:
            architect_sig = "default_architect"

        # Create engine
        engine = TransmutationEngine(architect_sig)

        # Apply GRIOT OS if requested
        if args.griot:
            engine = self.griot_os.wrap_transmutation_engine(engine)

        # Validate input
        if args.validate:
            input_report = self.guard.validate_input(args.pain)
            print(input_report)
            if not input_report.passed:
                if not args.force:
                    print("[ABORT] Input validation failed. Use --force to override.")
                    return

        # Execute transmutation
        try:
            engine.witness_pain_protocol(args.pain)
            engine.extract_code_protocol(args.custom_code)
            record = engine.redirect_energy_protocol(args.asset)

            # Validate output
            if args.validate:
                output_report = self.guard.validate_output(
                    args.pain,
                    record.extracted_code,
                    record.target_asset
                )
                print(output_report)

            # Export if requested
            if args.export:
                export_path = Path(args.export)
                engine.export_transmutation(record, str(export_path))

        except Exception as e:
            print(f"\n[ERROR] Transmutation failed: {e}")
            return

    def profile_command(self, args):
        """Manage PDS profiles"""
        if args.action == "create":
            print(f"\n[PDS] Creating profile for '{args.name}'...")

            # Interactive profile creation
            print("\nEnter your mythos (personal philosophy):")
            mythos = input("> ").strip()

            print("\nVoice intensity (0.0 = gentle, 1.0 = default, 2.0 = maximum):")
            try:
                intensity = float(input("> ").strip() or "1.0")
            except ValueError:
                intensity = 1.0

            profile = self.pds.create_profile(
                name=args.name,
                signature=args.signature,
                mythos=mythos,
                voice_intensity=intensity
            )

            print(self.pds.get_profile_summary())

        elif args.action == "load":
            try:
                profile = self.pds.load_profile(args.signature)
                print(self.pds.get_profile_summary())
            except FileNotFoundError:
                print(f"[ERROR] Profile '{args.signature}' not found.")
                print(f"Available profiles: {', '.join(self.pds.list_profiles())}")

        elif args.action == "list":
            profiles = self.pds.list_profiles()
            print(f"\n[PDS] Available Profiles ({len(profiles)}):")
            for sig in profiles:
                print(f"  - {sig}")

        elif args.action == "add-pattern":
            if not self.pds.current_profile:
                print("[ERROR] No profile loaded. Load a profile first.")
                return

            print(f"\nAdding custom pattern to '{self.pds.current_profile.signature}'")
            print("Pain keyword:")
            keyword = input("> ").strip()
            print("Extracted code:")
            code = input("> ").strip()

            self.pds.add_custom_pattern(keyword, code)

    def validate_command(self, args):
        """Validate a transmutation file"""
        import json

        try:
            with open(args.file, 'r') as f:
                data = json.load(f)

            pain = data.get('raw_experience', '')
            code = data.get('extracted_code', '')
            asset = data.get('target_asset', '')

            report = self.guard.validate_output(pain, code, asset)
            print(report)

        except FileNotFoundError:
            print(f"[ERROR] File not found: {args.file}")
        except json.JSONDecodeError:
            print(f"[ERROR] Invalid JSON in file: {args.file}")

    def history_command(self, args):
        """Show transmutation history"""
        # This would load from saved transmutation records
        print("\n[HISTORY] Feature coming soon - will show all transmutation records")

    def quick_command(self, args):
        """Quick one-shot transmutation"""
        record = transmute(
            architect=args.architect or "default",
            pain=args.pain,
            asset=args.asset,
            custom_code=args.code
        )
        print(f"\n[SUCCESS] Transmutation complete!")
        print(f"Code: {record.extracted_code}")


def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(
        description="ScrollFunnel Core - Sovereign Architect CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Quick transmutation
  %(prog)s quick "I was rejected by publishers" "My independent publishing empire"

  # Full transmutation with profile and validation
  %(prog)s transmute --profile divine_supreme --validate --export tx-001.json \\
    "The market rejected my scroll" "The Book of Inversions II"

  # Create a new profile
  %(prog)s profile create divine_supreme "Divine Supreme"

  # Add custom pattern to profile
  %(prog)s profile add-pattern
        """
    )

    subparsers = parser.add_subparsers(dest='command', help='Commands')

    # Quick transmute command
    quick_parser = subparsers.add_parser('quick', help='Quick one-shot transmutation')
    quick_parser.add_argument('pain', help='The painful experience')
    quick_parser.add_argument('asset', help='Target asset to create')
    quick_parser.add_argument('--architect', help='Architect signature')
    quick_parser.add_argument('--code', help='Custom code extraction')

    # Full transmute command
    transmute_parser = subparsers.add_parser('transmute', help='Full transmutation with all features')
    transmute_parser.add_argument('pain', help='The painful experience')
    transmute_parser.add_argument('asset', help='Target asset to create')
    transmute_parser.add_argument('--profile', help='PDS profile to use')
    transmute_parser.add_argument('--custom-code', help='Custom code extraction')
    transmute_parser.add_argument('--griot', action='store_true', help='Apply GRIOT OS')
    transmute_parser.add_argument('--validate', action='store_true', help='Run Gemini Guard validation')
    transmute_parser.add_argument('--force', action='store_true', help='Force transmutation even if validation fails')
    transmute_parser.add_argument('--export', help='Export transmutation to JSON file')

    # Profile management
    profile_parser = subparsers.add_parser('profile', help='Manage PDS profiles')
    profile_parser.add_argument('action', choices=['create', 'load', 'list', 'add-pattern'],
                                help='Profile action')
    profile_parser.add_argument('signature', nargs='?', help='Profile signature')
    profile_parser.add_argument('name', nargs='?', help='Profile name (for create)')

    # Validate command
    validate_parser = subparsers.add_parser('validate', help='Validate a transmutation file')
    validate_parser.add_argument('file', help='Path to transmutation JSON file')

    # History command
    history_parser = subparsers.add_parser('history', help='Show transmutation history')

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    cli = ArchitectCLI()

    # Route to appropriate command
    if args.command == 'quick':
        cli.quick_command(args)
    elif args.command == 'transmute':
        cli.transmute_command(args)
    elif args.command == 'profile':
        cli.profile_command(args)
    elif args.command == 'validate':
        cli.validate_command(args)
    elif args.command == 'history':
        cli.history_command(args)


if __name__ == '__main__':
    main()
