dial = 50
d2 = 50
p1 = 0
p2 = 0
p3 = 0
t1 = ["L68", "L30", "R48", "L5", "R60", "L55", "L1", "L99", "R14", "L82"]
t2 = ["R1000"]

with open("input", "r") as f:
    for number in f:
        # Check if dial needs to be moved "up" or "down".
        if number[0] == "R":
            number = int(number.lstrip("R"))
        else:
            number = -int(number.lstrip("L"))

        dial += number

        # "rotates" the dial.
        while dial < 0 or dial > 99:
            p2 += 1
            if dial < 0:
                dial += 100
            else:
                dial -= 100

        # Adds up 0s to passcode.
        if dial == 0:
            p1 += 1


# Brute force way.
with open("input", "r") as f2:
    for instruction in f2:
        n = int(instruction.lstrip("RL"))
        if instruction[0] == "R":
            while n > 0:
                if d2 == 99:
                    d2 = 0
                else:
                    d2 += 1
                if d2 == 0:
                    p3 += 1
                n -= 1
        else:
            while n > 0:
                if d2 == 0:
                    d2 = 99
                else:
                    d2 -= 1
                if d2 == 0:
                    p3 += 1
                n -= 1


print("Passcode 1: " + str(p1))
print("Passcode 2: " + str(p2))
print("Brute force passcode: " + str(p3))
