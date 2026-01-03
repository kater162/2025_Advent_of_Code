# Part 1
result = 0

with open("input", "r") as f:
    for bat_bank in f.read().split():
        bbl = list(bat_bank)
        b1 = max(bbl)
        b1i = bbl.index(b1)

        if b1i == len(bbl) - 1:
            b2 = b1
            bbl.pop()
            b1 = max(bbl)
        else:
            b2 = max(bbl[b1i + 1 :])

        result += int(str(b1) + str(b2))

print("Result: " + str(result))

# Part 2
r2 = 0
with open("input", "r") as f:
    for bat_bank in f.read().split():
        bbl = list(bat_bank)
        while len(bbl) > 12:
            print("Min: " + str(min(bbl)))
            bbl.remove(min(bbl))
        # This line is cursed.
        print("".join(map(str, bbl)))
        r2 += int("".join(map(str, bbl)))

print("Result 2: " + str(r2))
