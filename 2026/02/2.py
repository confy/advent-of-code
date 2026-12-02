with open("input.txt") as f:
    data = f.read().strip()

WAYPOINTS="roygbv"

smol = "obbvb"

# data = smol

steps= 0
cursor = 0
part1 = 0
for c in data:
    if c in WAYPOINTS:
        t = WAYPOINTS.index(c)
        steps += (t - cursor - 1) % 6 + 1
        cursor = t

part1 = steps


smol2 = "rybryb"
# data = smol2

# from itertools import permutations

# max_steps = 0
# # really slow lol
# for perm in permutations(data):
#     steps = 0
#     cursor = 0
#     for c in perm:
#         if c in WAYPOINTS:
#             t = WAYPOINTS.index(c)
#             steps += (t - cursor - 1) % 6 + 1
#             cursor = t
#     max_steps = max(max_steps, steps)

# part2 = max_steps

# betterr..
def walk(seq):
    steps = cursor = 0
    for c in seq:
        if c in WAYPOINTS:
            t = WAYPOINTS.index(c)
            steps += (t - cursor - 1) % 6 + 1
            cursor = t
    return steps

part1 = walk(data)
part2 = walk(sorted((c for c in data if c in WAYPOINTS), key=lambda c: -WAYPOINTS.index(c) % 6))


print(part1, part2)