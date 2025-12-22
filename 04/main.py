result = 0
matrix = []
x = 0
y = 0

with open("input", "r") as f:
    for line in f.read().split():
        matrix.append(list(line))

for y, row in enumerate(matrix):
    for x, col in enumerate(row):
        # Skips if current position has no roll.
        if matrix[y][x] != "@":
            continue

        roll_counter = 0

        # Checks all adjacent positions
        for col_range in range(-1, 2):
            for row_range in range(-1, 2):
                # Skips the center postion.
                if col_range == 0 and row_range == 0:
                    continue

                # Defines coordinates to check.
                check_x = x + col_range
                check_y = y + row_range

                # Checks that coordiantes are within bounds.
                if not (0 <= check_x <= (len(row) - 1)):
                    continue
                if not (0 <= check_y <= (len(matrix) - 1)):
                    continue

                # Checks if there is a roll at the location.
                if matrix[check_y][check_x] == "@":
                    roll_counter += 1

        if roll_counter < 4:
            result += 1

print("Result " + str(result))
