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
