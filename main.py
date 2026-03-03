"""
Minecraft Save File Editor - Week 20
Reads and edits Minecraft player.dat save files (converted to text format)
"""

# ============================================================================
# WEEK 19 FUNCTIONS (Already implemented from previous week)
# ============================================================================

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
            parts = line.split(": ")
            if len(parts) == 2:
                return parts[1]
    return None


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


def display_inventory(lines):
    """
    Display the player's inventory items.

    Args:
        lines: List of player data lines
    """
    print("\nInventory:")
    for line in lines:
        if "Inventory" in line and ".id:" in line:
            # Extract slot number and item ID
            parts = line.split(".")
            slot = parts[1]
            item_id = line.split(": ")[1]

            # Find the count for this slot
            count_key = f"Inventory.{slot}.count"
            count = find_value(lines, count_key)

            # Clean up item ID (remove minecraft: prefix)
            if "minecraft:" in item_id:
                item_id = item_id.replace("minecraft:", "")

            print(f"  Slot {slot} - {item_id} x {count}")


def display_current_stats(lines):
    """
    Display the current player statistics in a readable format.

    Args:
        lines: List of player data lines
    """
    print("\n" + "=" * 50)
    print("CURRENT PLAYER STATS")
    print("=" * 50)

    # Get basic stats
    health = find_value(lines, "Health")
    hunger = find_value(lines, "foodLevel")
    xp = find_value(lines, "XpLevel")

    # Get position
    x = find_value(lines, "Pos.0")
    y = find_value(lines, "Pos.1")
    z = find_value(lines, "Pos.2")

    # Display stats
    print(f"Health: {health}")
    print(f"Hunger: {hunger}")
    print(f"XP Level: {xp}")
    print(f"Position: X={x}, Y={y}, Z={z}")

    # Display inventory
    display_inventory(lines)

    print("=" * 50)


# ============================================================================
# WEEK 20 FUNCTIONS (NEW - Editing and Writing)
# ============================================================================

def update_value(lines, key, new_value):
    """
    Find a line with a specific key and update its value.

    Args:
        lines: List of data lines
        key: Key to search for (e.g., "Health")
        new_value: New value to set (will be converted to string)

    Returns:
        True if value was updated, False if key not found
    """
    new_value = str(new_value)
    for index, line in enumerate(lines):
        if key in line:
            lines[index] = f"{key}: {new_value}"
            return True
    return False

def write_player_data(filename, lines):
    """
    Write the list of lines back to a text file.

    Args:
        filename: Name of the file to write
        lines: List of data lines to write
    """
    with open(filename, 'w') as file:
        for line in lines:
            file.write(line + '\n')

def edit_health(lines):
    """
    Edit the player's health value.

    Args:
        lines: List of player data lines
    """
    current_health = find_value(lines, "Health")
    print(f"Health: {current_health}")
    new_health = get_number_input("Enter new Health: ", min_value=0, max_value=20)
    update_value(lines, "Health", new_health)
    print(f"Health Successfully updated to {new_health}")


# STEP 3b: Edit Hunger

def edit_hunger(lines):
    """
    Edit the player's hunger (food level).

    Args:
        lines: List of player data lines
    """
    current_hunger = find_value(lines, "foodLevel")
    print(f"Hunger: {current_hunger}")
    new_hunger = get_number_input("Enter new Hungers: ", min_value=0, max_value=20)
    update_value(lines, "foodLevel", new_hunger)
    print(f"Hunger Successfully updated to {new_hunger}")


# STEP 3c: Edit XP

def edit_xp(lines):
    """
    Edit the player's experience level.

    Args:
        lines: List of player data lines
    """
    current_xp = find_value(lines, "XpLevel")
    print(f"Hunger: {current_xp}")
    new_xp = get_number_input("Enter new XP: ", min_value=0)
    update_value(lines, "XpLevel", new_xp)
    print(f"XP Successfully updated to {new_xp}")

# STEP 3d: Edit Position

def edit_position(lines):
    """
    Edit the player's X, Y, Z coordinates.

    Args:
        lines: List of player data lines
    """
    current_x, current_y, current_z = find_value(lines, "Pos.0"), find_value(lines, "Pos.1"), find_value(lines, "Pos.2")
    print(f"X: {current_x} Y: {current_y} Z: {current_z}")
    new_x, new_y, new_z = get_number_input("Enter new X position: "), get_number_input("Enter new Y position: "), get_number_input("Enter new Z position: ")
    for key, new_pos in zip(["Pos.0", "Pos.1", "Pos.2"], [new_x, new_y, new_z]):
        update_value(lines, key, new_pos)


# ============================================================================
# MENU AND MAIN PROGRAM (Provided - integrates all the functions above)
# ============================================================================

def display_edit_menu():
    """
    Display the main editing menu.
    """
    print("\n" + "=" * 50)
    print("EDIT PLAYER DATA")
    print("=" * 50)
    print("1. Edit Health")
    print("2. Edit Hunger")
    print("3. Edit XP Level")
    print("4. Edit Position")
    print("5. Save and Exit")
    print("=" * 50)


def main():
    """
    Main program - reads player data, provides editing menu, and saves changes.
    """
    print("=" * 50)
    print("MINECRAFT SAVE FILE EDITOR")
    print("=" * 50)
    print("\nThis program edits player1_data.txt")
    print("Make sure you've converted player1.dat to player1_data.txt first!")
    print("(Run: python3 nbt_to_txt.py player1.dat)\n")

    # WEEK 19 CODE: Read and display player data
    try:
        lines = read_player_data("player1_data.txt")
    except FileNotFoundError:
        print("✗ Error: player1_data.txt not found!")
        print("  Please run: python3 nbt_to_txt.py player1.dat")
        return

    display_current_stats(lines)

    # WEEK 20 CODE: Editing menu loop
    while True:
        display_edit_menu()
        choice = get_number_input("Enter your choice (1-5): ", min_value=1, max_value=5)

        if choice == 1:
            edit_health(lines)
            display_current_stats(lines)

        elif choice == 2:
            edit_hunger(lines)
            display_current_stats(lines)

        elif choice == 3:
            edit_xp(lines)
            display_current_stats(lines)

        elif choice == 4:
            edit_position(lines)
            display_current_stats(lines)
        elif choice == 5:
            # Save and Exit
            write_player_data("player1_data.txt", lines)
            print("\n" + "=" * 50)
            print("✓ Changes saved to player1_data.txt")
            print("=" * 50)
            print("\nTo convert back to Minecraft format, run:")
            print("  python3 txt_to_nbt.py player1_data.txt player1.dat")
            print("\nGoodbye!")
            break


# Run the program
if __name__ == "__main__":
    main()
