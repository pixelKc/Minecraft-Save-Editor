#!/usr/bin/env python3
"""
NBT to TXT Converter for Minecraft Player Data
Converts Minecraft player.dat files (NBT format) to human-readable text format.

This tool is provided for educational purposes to help students learn file I/O.
Students don't need to understand the NBT parsing code - they just need to run this
script to convert .dat files to .txt files that they can read and edit.

Usage: python nbt_to_txt.py <input.dat>
Example: python nbt_to_txt.py player1.dat

The script will create a file named <input>_data.txt with the converted data.

Requirements: pip install NBT
"""

import sys

try:
    from nbt import nbt
except ImportError:
    print("Error: NBT library not installed")
    print("Please install it with: pip install NBT")
    sys.exit(1)


def flatten_nbt(tag, prefix=""):
    """
    Flatten NBT data into dot-notation key-value pairs.

    Args:
        tag: NBT tag (compound, list, or primitive)
        prefix: Current key prefix for nested data

    Returns:
        List of (key, value) tuples in dot notation
    """
    result = []

    # Handle compound tags (dictionaries)
    if isinstance(tag, nbt.TAG_Compound):
        for key in tag.keys():
            new_prefix = f"{prefix}.{key}" if prefix else key
            result.extend(flatten_nbt(tag[key], new_prefix))

    # Handle list tags
    elif isinstance(tag, nbt.TAG_List):
        for i, item in enumerate(tag.tags):
            new_prefix = f"{prefix}.{i}"
            result.extend(flatten_nbt(item, new_prefix))

    # Handle primitive values
    else:
        # Get the actual value from the NBT tag
        if hasattr(tag, 'value'):
            value = tag.value
        else:
            value = tag

        # Convert byte arrays and int arrays to more readable format
        if isinstance(tag, (nbt.TAG_Byte_Array, nbt.TAG_Int_Array, nbt.TAG_Long_Array)):
            # For UUID arrays, keep as comma-separated list
            value = ','.join(str(v) for v in value)

        result.append((prefix, value))

    return result


def convert_nbt_to_txt(input_file, output_file):
    """
    Convert a Minecraft player.dat file (NBT format) to readable text format.

    Args:
        input_file: Path to the input .dat file
        output_file: Path to the output .txt file

    Returns:
        bool: True if conversion succeeded, False otherwise
    """
    try:
        # Load NBT file (handles gzip compression automatically)
        nbtfile = nbt.NBTFile(input_file, 'rb')

        # Flatten to dot notation
        flattened = flatten_nbt(nbtfile)

        # Sort by key for consistent output
        flattened.sort(key=lambda x: x[0])

        # Write to text file
        with open(output_file, 'w', encoding='utf-8') as f:
            for key, value in flattened:
                f.write(f"{key}: {value}\n")

        print(f"✓ Successfully converted {input_file} to {output_file}")
        print(f"  Total data fields: {len(flattened)}")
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
    """Main entry point for the NBT to TXT converter."""
    if len(sys.argv) != 2:
        print("Usage: python nbt_to_txt.py <input.dat>")
        print("Example: python nbt_to_txt.py player1.dat")
        sys.exit(1)

    input_file = sys.argv[1]

    # Generate output filename by replacing .dat with _data.txt
    if input_file.endswith('.dat'):
        output_file = input_file[:-4] + '_data.txt'
    else:
        output_file = input_file + '_data.txt'

    success = convert_nbt_to_txt(input_file, output_file)
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
