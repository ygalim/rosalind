import sys

with open(sys.argv[1]) as f:
    sequence, motif = f.read().strip().split('\n')

positions = []

for i in range(0, len(sequence) - len(motif) + 1):
    if sequence[i:i + len(motif)] == motif:
        positions.append(i+1)

print(*positions)

