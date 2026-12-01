with open("input.txt") as f:
    lines = [l.strip() for l in f.readlines()]

counts = {}

for line in lines:
    counts[line] = counts.get(line, 0) + 1

sorted_counts = sorted(counts.items(), key=lambda x: x[1])
top_three = sorted_counts[-3:]
last_three = sorted_counts[:3]

part1=1
part2=1
for line, count in top_three:
    part1 *= int(line)

for line, count in last_three:
    part2 *= int(line)


print(f"Part 1: {part1}")
print(f"Part 2: {part2}")
