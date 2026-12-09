import sys

with open(sys.argv[1]) as f:
    sequences = f.read().strip().split('\n')
distance = 0
for i in range(0, len(sequences[0])):
    if sequences[0][i] != sequences[1][i]:
        distance += 1
print(distance)
