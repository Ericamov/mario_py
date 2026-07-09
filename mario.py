# Prompt user for number of rows
def get_height(min, max):
    while True:
        try:
            height = int(input("What's the height? "))

            # If input is a number, check if it's in range
            if min <= height <= max:
                return height
            else:
                print("Number out of range")

        # Check if input is a number
        except ValueError:
            print("Not a valid number")


# Print each row
def print_rows(height):
    GAP = "  "

    for i in range(height):
        # Define number of bricks and spaces
        initial_spaces = " " * (height - (i + 1))
        blocks = "#" * (i + 1)

        # Print row
        print(initial_spaces + blocks + GAP + blocks)


# Get a number between 1 and 8 and print pyramid of that height
height = get_height(1, 8)
print_rows(height)
