li = []
result = 0


# Print function for debugging.
def pb():
    print("Debug:")
    for i in li:
        print("".join(i))


with open("input", "r") as f:
    for i in f.read().splitlines():
        li.append(list(i))

pb()

for y, line in enumerate(li[:-1]):
    for x, s in enumerate(line):
        if s == "S":
            li[y + 1][x] = "|"
        if s == "|":
            if li[y + 1][x] == "^":
                result += 1
                match x:
                    # Left most space.
                    case 0:
                        li[y + 1][x + 1] = "|"
                    # Right most space.
                    # I also can't fully figure out how to dinamically get a value for this...
                    case 142:
                        li[y + 1][x - 1] = "|"
                    case _:
                        li[y + 1][x - 1] = "|"
                        li[y + 1][x + 1] = "|"
            else:
                li[y + 1][x] = "|"
    pb()

print(result)
