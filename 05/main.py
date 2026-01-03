import copy

# Part 1

ingredients = 0
fresh = set()

with open("input", "r") as f:
    # Separetes the ranges from the IDs.
    id_ranges, ids = f.read().split("\n\n")
    id_list = list(map(int, ids.split()))

    for ranges in id_ranges.split():
        r = list(map(int, ranges.split("-")))
        for id in id_list:
            if r[0] <= id <= r[1]:
                # This paired with id_list.remove(id) gave me an answer that is 3 short.
                # ingredients += 1
                # id_list.remove(id)
                fresh.add(id)

# print("Fresh ingrdients: " + str(ingredients))
print("Fresh ingrdients: " + str(len(fresh)))

# Part 2

r1 = []
r2 = []
result = 0

# Generates the list of ranges.
with open("example", "r") as f:
    id_range = f.read().split("\n\n")[0].split()
    for ranges in id_range:
        r1.append(list(map(int, ranges.split("-"))))

r1.sort()
y = 0
l1 = []
l2 = []
result2 = 0
for i in range(len(r1) - 1):
    if r1[i + 1][0] - r1[i][1] > 0:
        y += r1[i + 1][0] - r1[i][1] - 1

for i in range(len(r1)):
    l1.append(r1[i][0])
    l2.append(r1[i][1])

result2 = len(range(min(l1), max(l2) + 1)) - y


wl = 0
while True:
    r1.sort()
    global_merge = False
    for_merge = False
    print("While Loop : " + str(wl))
    wl += 1

    # Checks if range in postion 'i' can be merged with 'i + 1'.
    for i in range(len(r1) - 1):
        print("For Loop: " + str(i))
        # If the last range was merged skip this one.
        if for_merge:
            print("Skipping check since last loop had a merge.")
            for_merge = False
            if i + 2 == len(r1):
                print("####### Last item not merged, adding to r2! " + str(r1[i + 1]))
                r2.append(r1[i + 1])
            continue

        print("r1[i]: " + str(r1[i]) + " r1[i + 1]: " + str(r1[i + 1]))
        if (r1[i + 1][0] <= r1[i][0] <= r1[i + 1][1]) or (
            r1[i + 1][0] <= r1[i][1] <= r1[i + 1][1]
        ):
            print("Ranges can be merged!")
            # Defines the start of the new range.
            if r1[i][0] <= r1[i + 1][0]:
                t1 = r1[i][0]
            else:
                t1 = r1[i + 1][0]

            # Defines the end of the new range.
            if r1[i][1] >= r1[i + 1][1]:
                t2 = r1[i][1]
            else:
                t2 = r1[i + 1][1]

            r2.append([t1, t2])
            print("New range: " + str([t1, t2]))
            global_merge = True
            for_merge = True

        else:
            print("Range can't be merged! Adding r1[i] to r2 " + str(r1[i]))
            r2.append(r1[i])

            if i + 2 == len(r1):
                print("Last item not merged, adding to r2! " + str(r1[i + 1]))
                r2.append(r1[i + 1])

        # print("R1: " + str(r1))
        # print("R2: " + str(r2))

    if not global_merge:
        break
    else:
        r1 = copy.deepcopy(r2)
        r2.clear()

print("Final R1: " + str(r1))
for i in r1:
    result += i[1] - i[0] + 1

print("Range length: " + str(result))
print("Y: " + str(y))
print("Result2: " + str(result2))
