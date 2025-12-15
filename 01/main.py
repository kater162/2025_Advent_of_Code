dial = 50
passcode = 0
# placeholder_steps = ["L68", "L30", "R48", "L5", "R60", "L55", "L1", "L99", "R14", "L82"]

with open("input", "r") as f:
    for number in f:
        # Check if dial needs to be moved "up" or "down".
        if number[0] == "R":
            number = int(number.lstrip("R"))
        else:
            number = -int(number.lstrip("L"))

        dial = dial + number

        # "rotates" the dial.
        while dial < 0 or dial > 99:
            if dial < 0:
                dial = dial + 100
            else:
                dial = dial - 100

        # Adds up 0s to passcode.
        if dial == 0:
            passcode = passcode + 1

print("Code: " + str(passcode))
