import math

li = []
result = 0

with open("input", "r") as f:
    for i in f.read().splitlines():
        li.append(i.split())

op_list = li.pop()
wl = list(zip(*li))

for i, o in enumerate(op_list):
    if o == "+":
        result += math.fsum(list(map(int, wl[i])))
    if o == "*":
        result += math.prod(list(map(int, wl[i])))

print(int(result))
