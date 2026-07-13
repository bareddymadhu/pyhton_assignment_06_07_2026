# Print a 5x5 checkerboard pattern using nested for loops.

# The outer loop controls the rows.
for row in range(5):
    # Create an empty string to store the current row's pattern.
    line = ""

    # The inner loop controls the columns.
    for col in range(5):
        # If the sum of the row and column indices is even,
        # print an asterisk (*). Otherwise, print a dot (.).
        # This creates the alternating checkerboard pattern.
        if (row + col) % 2 == 0:
            line += "*"
        else:
            line += "."

    # Print the completed row before moving to the next one.
    print(line)
