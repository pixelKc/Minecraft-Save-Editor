"""
Minecraft Save File Viewer - Week 19
Reads Minecraft player.dat save files (converted to text format) and displays player stats
"""

# ============================================================================
# WEEK 19 FUNCTIONS (File Reading and Data Display)
# ============================================================================

# HELPER FUNCTION (Provided - for validating numeric input)
def get_number_input(prompt, min_value=None, max_value=None):
    """
    Get a valid number from the user with optional range validation.

    Args:
        prompt: Message to display to user
        min_value: Minimum valid value (None = no minimum)
        max_value: Maximum valid value (None = no maximum)

    Returns:
        The validated number (int or float depending on input)
    """
    while True:
        try:
            user_input = input(prompt)

            # Try int first, then float
            if '.' in user_input:
                number = float(user_input)
            else:
                number = int(user_input)

            # Check range if specified
            if min_value is not None and number < min_value:
                print(f"✗ Must be at least {min_value}. Please try again.")
                continue
            if max_value is not None and number > max_value:
                print(f"✗ Must be at most {max_value}. Please try again.")
                continue

            return number
        except ValueError:
            print("✗ Invalid number. Please try again.")

def read_player_data(filename):
    """
    Read player data from a text file into a list of lines.

    Args:
        filename: Name of the text file to read

    Returns:
        List of lines from the file (without newline characters)
    """
    lines = []
    with open(filename, 'r') as file:
        for line in file:
            lines.append(line.strip())
    return lines


def find_value(lines, key):
    """
    Search for a specific key in the data and return its value.

    Args:
        lines: List of data lines
        key: Key to search for (e.g., "Health", "Pos.0")

    Returns:
        The value as a string, or None if not found
    """
    for line in lines:
        if key in line:
            value = line.split(": ")[1]
            return value
    return None


def display_inventory(lines):
    """
    Display the player's inventory items.

    Args:
        lines: List of player data lines
    """
    print("\nInventory:")
    for line in lines:
        if "Inventory" in line and ".id:" in line:
            slot = line.split(".")[1]
            item_id = line.split(": ")[1].split("minecraft:")[1]

            count_key = f"Inventory.{slot}.count"
            count = find_value(lines, count_key)

            print(f"Slot {slot} - {item_id} x {count}")

def display_current_stats(lines):
    """
    Display the current player statistics in a readable format.

    Args:
        lines: List of player data lines
    """
    print("\n" + "=" * 50)
    print("CURRENT PLAYER STATS")
    print("=" * 50)

    for key in ["Health", "foodLevel", "XpLevel"]:
        print(f"{key}: {find_value(lines, key)}")
    print(f"X: {find_value(lines, "Pos.0")}")
    print(f"Y: {find_value(lines, "Pos.1")}")
    print(f"Z: {find_value(lines, "Pos.2")}")
    display_inventory(lines)


# ============================================================================
# MAIN PROGRAM (Provided - calls the functions you implement)
# ============================================================================


def main():
    """
    Main program - reads and displays player data from a Minecraft save file.
    """
    print("=" * 50)
    print("MINECRAFT SAVE FILE VIEWER")
    print("=" * 50)
    print("\nThis program displays player stats from a Minecraft save file.")
    print("Make sure you've converted the .dat file to .txt format first!")
    print("(Run: python3 nbt_to_txt.py player1.dat)\n")

    # You can change this filename to view different player files
    # Options: "player1_data.txt" or "player2_data.txt" or
    #           your own save files that you create using nbt_to_txt.py
    filename = "player1_data.txt"

    # Read and display player data
    try:
        lines = read_player_data(filename)
        display_current_stats(lines)
    except FileNotFoundError:
        print(f"✗ Error: {filename} not found!")
        print("  Please run: python3 nbt_to_txt.py player1.dat")
        return

    print("\nTo view a different player file, change the 'filename' variable in main().")


# Run the program
if __name__ == "__main__":
    main()
