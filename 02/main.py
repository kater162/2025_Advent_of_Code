result = 0
t1 = [
    "11-22",
    "95-115",
    "998-1012",
    "1188511880-1188511890",
    "222220-222224",
    "1698522-1698528",
    "446443-446449",
    "38593856-38593862",
]

# Part 1
with open("input", "r") as f:
    for id_range in f.read().split(","):
        # print("ID range: " + id_range)
        range_list = id_range.split("-")
        for id in range(int(range_list[0]), int(range_list[1])):
            # print("ID: " + str(id))
            id_l = len(str(id))
            # print("ID Lengh: " + str(id_l))s
            if id_l % 2 == 0:
                fh = str(id)[: int(id_l / 2)]
                sh = str(id)[int(id_l / 2) :]
                # print("First half: " + fh + " Second half: " + sh)
                if int(fh) == int(sh):
                    # print("Added")
                    result += id

print("Result: " + str(result))


# Part 2
with open("input", "r") as f:
    for id_range in f.read().split(","):
        range_list = id_range.split("-")
        for id in range(int(range_list[0], int(range_list[1]))):
            id_l = len(str(id))
