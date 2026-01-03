import copy

# Part 1
result = 0
matrix = []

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

print("Result 1:" + str(result))


# Part 2
matrix_1 = []
result_2 = 0

with open("input", "r") as f:
    for line in f.read().split():
        matrix_1.append(list(line))

matrix_2 = copy.deepcopy(matrix_1)
while True:
    temp_result = 0
    for y, row in enumerate(matrix_1):
        for x, col in enumerate(row):
            # Skips if current position has no roll.
            if matrix_1[y][x] != "@":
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
                    if not (0 <= check_y <= (len(matrix_1) - 1)):
                        continue

                    # Checks if there is a roll at the location.
                    if matrix_1[check_y][check_x] == "@":
                        roll_counter += 1

            if roll_counter < 4:
                temp_result += 1
                matrix_2[y][x] = "."

    # Check if no rolls could be removed and exits loop or update matrix for next round.
    if temp_result == 0:
        break
    else:
        result_2 += temp_result
        matrix_1 = copy.deepcopy(matrix_2)

print("Result 2: " + str(result_2))
