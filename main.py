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

# STEP 1: Read Player Data from File
def read_player_data(filename):
    """
    Read player data from a text file into a list of lines.

    Args:
        filename: Name of the text file to read

    Returns:
        List of lines from the file (without newline characters)
    """
    # TODO: STEP #1: Write the read_player_data function
    # Create an empty list called 'lines'
    # Open the file in read mode using 'with open(filename, 'r') as file:'
    # Loop through each line in the file with 'for line in file:'
    # Strip the newline and append to the list
    # Return the lines list
    pass


# STEP 2: Find Values in Player Data
def find_value(lines, key):
    """
    Search for a specific key in the data and return its value.

    Args:
        lines: List of data lines
        key: Key to search for (e.g., "Health", "Pos.0")

    Returns:
        The value as a string, or None if not found
    """
    # TODO: STEP #2: Write the find_value function
    # Loop through each line in the lines list
    # Check if the key is in the line using the 'in' operator
    # If found, split the line on ": " to separate key and value
    # Return the value (second part after splitting)
    # If not found after checking all lines, return None
    pass


# STEP 3: Display Player Inventory
def display_inventory(lines):
    """
    Display the player's inventory items.

    Args:
        lines: List of player data lines
    """
    # TODO: STEP #3: Write the display_inventory function
    # Print the header "\nInventory:"
    # Loop through all lines
    # Look for lines containing both "Inventory" and ".id:"
    # For each inventory item:
    #   - Extract the slot number using .split(".")
    #   - Extract the item ID by splitting on ": "
    #   - Use find_value() to get the count for that slot
    #   - Clean up the item ID by removing "minecraft:" prefix
    #   - Print in format: "  Slot {slot} - {item_id} x {count}"
    pass


# STEP 4: Display All Player Stats
def display_current_stats(lines):
    """
    Display the current player statistics in a readable format.

    Args:
        lines: List of player data lines
    """
    # TODO: STEP #4: Write the display_current_stats function
    # Print header: "\n" + "=" * 50 and "CURRENT PLAYER STATS"
    # Use find_value() to get: Health, foodLevel, XpLevel
    # Use find_value() to get position: Pos.0, Pos.1, Pos.2
    # Print all the stats with labels
    # Call display_inventory(lines) to show the inventory
    # Print footer: "=" * 50
    pass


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
