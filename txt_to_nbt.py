#!/usr/bin/env python3
"""
TXT to NBT Converter for Minecraft Player Data
Converts human-readable text format back to Minecraft player.dat files (NBT format).

This tool validates student edits and converts them back to Minecraft-compatible format.
If the text file has errors, this script will report them.

Usage: python txt_to_nbt.py <input_data.txt> <output.dat>
Example: python txt_to_nbt.py player1_data.txt player1.dat

Note: This requires the original .dat file to exist (it modifies a copy).
The original filename is inferred from the input filename.

Requirements: pip install NBT
"""

import sys
import os

try:
    from nbt import nbt
except ImportError:
    print("Error: NBT library not installed")
    print("Please install it with: pip3 install NBT")
    sys.exit(1)


def parse_txt_line(line):
    """
    Parse a single line from the text file.

    Args:
        line: Text line in format "key: value"

    Returns:
        tuple: (key, value) or None if invalid
    """
    line = line.strip()
    if not line or ':' not in line:
        return None

    parts = line.split(': ', 1)
    if len(parts) != 2:
        return None

    return parts[0], parts[1]


def set_nbt_value(nbt_root, key_path, value_str):
    """
    Set a value in the NBT structure using dot notation.

    Args:
        nbt_root: Root NBT compound tag
        key_path: Dot-notation path to the value (e.g., "Health" or "Inventory.0.count")
        value_str: String representation of the new value

    Returns:
        bool: True if value was set successfully, False otherwise
    """
    keys = key_path.split('.')
    current = nbt_root

    try:
        # Navigate to the parent of the target
        for key in keys[:-1]:
            if key.isdigit():
                # List index
                index = int(key)
                current = current.tags[index]
            else:
                # Dictionary key
                current = current[key]

        # Set the final value
        final_key = keys[-1]

        if final_key.isdigit():
            # Setting a list element
            index = int(final_key)
            target_tag = current.tags[index]
        else:
            # Setting a dictionary value
            target_tag = current[final_key]

        # Update the value based on the tag type
        if isinstance(target_tag, nbt.TAG_String):
            target_tag.value = value_str
        elif isinstance(target_tag, nbt.TAG_Byte):
            target_tag.value = int(value_str)
        elif isinstance(target_tag, nbt.TAG_Short):
            target_tag.value = int(value_str)
        elif isinstance(target_tag, nbt.TAG_Int):
            target_tag.value = int(value_str)
        elif isinstance(target_tag, nbt.TAG_Long):
            # Handle 'L' suffix from long values
            value_str = value_str.rstrip('L')
            target_tag.value = int(value_str)
        elif isinstance(target_tag, nbt.TAG_Float):
            target_tag.value = float(value_str)
        elif isinstance(target_tag, nbt.TAG_Double):
            target_tag.value = float(value_str)
        elif isinstance(target_tag, (nbt.TAG_Byte_Array, nbt.TAG_Int_Array, nbt.TAG_Long_Array)):
            # Arrays are stored as comma-separated values
            if ',' in value_str:
                values = [int(v.strip()) for v in value_str.split(',')]
            else:
                values = [int(value_str)]
            target_tag.value = values
        else:
            print(f"Warning: Unknown tag type for {key_path}: {type(target_tag)}")
            return False

        return True

    except (KeyError, IndexError, AttributeError) as e:
        print(f"Warning: Could not set {key_path}: {e}")
        return False
    except ValueError as e:
        print(f"Warning: Invalid value for {key_path}: {e}")
        return False


def convert_txt_to_nbt(input_file, output_file, original_dat_file):
    """
    Convert a text file back to Minecraft player.dat format (NBT).

    Args:
        input_file: Path to the input .txt file
        output_file: Path to the output .dat file
        original_dat_file: Path to original .dat file (required for structure)

    Returns:
        bool: True if conversion succeeded, False otherwise
    """
    try:
        # Load original NBT file
        if not os.path.exists(original_dat_file):
            print(f"✗ Error: Original file '{original_dat_file}' not found")
            print(f"  The original .dat file is required to preserve the NBT structure")
            return False

        nbtfile = nbt.NBTFile(original_dat_file, 'rb')

        # Read text file and apply changes
        flattened_data = {}
        line_num = 0
        updated_count = 0
        error_count = 0

        with open(input_file, 'r', encoding='utf-8') as f:
            for line in f:
                line_num += 1
                parsed = parse_txt_line(line)
                if parsed is None:
                    if line.strip():  # Non-empty line that couldn't be parsed
                        print(f"Warning: Skipping invalid line {line_num}: {line.strip()}")
                        error_count += 1
                    continue

                key, value = parsed
                flattened_data[key] = value

        if not flattened_data:
            print("✗ Error: No valid data found in text file")
            return False

        print(f"Read {len(flattened_data)} data fields from {input_file}")

        # Apply all changes to the NBT structure
        for key_path, value_str in flattened_data.items():
            if set_nbt_value(nbtfile, key_path, value_str):
                updated_count += 1

        # Write the modified NBT file
        nbtfile.write_file(output_file)

        print(f"✓ Successfully converted {input_file} to {output_file}")
        print(f"  Updated {updated_count} fields")
        if error_count > 0:
            print(f"  {error_count} lines had errors and were skipped")
        print(f"  The file is ready to use in Minecraft!")
        return True

    except FileNotFoundError:
        print(f"✗ Error: File '{input_file}' not found")
        return False
    except Exception as e:
        print(f"✗ Error converting file: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """Main entry point for the TXT to NBT converter."""
    if len(sys.argv) < 3:
        print("Usage: python txt_to_nbt.py <input_data.txt> <output.dat>")
        print("Example: python txt_to_nbt.py player1_data.txt player1.dat")
        print("\nNote: The original .dat file must exist. The script will look for:")
        print("  - Same filename as output.dat")
        print("  - Or filename derived from input (e.g., player1_data.txt -> player1.dat)")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    # Determine original .dat file
    # First, check if output file exists (use it as template)
    if os.path.exists(output_file):
        original_file = output_file
    else:
        # Try to infer from input filename (e.g., player1_data.txt -> player1.dat)
        if input_file.endswith('_data.txt'):
            original_file = input_file[:-9] + '.dat'
        else:
            print(f"✗ Error: Cannot determine original .dat file")
            print(f"  Please ensure the original .dat file exists")
            sys.exit(1)

    success = convert_txt_to_nbt(input_file, output_file, original_file)
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
