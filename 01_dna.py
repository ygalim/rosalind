import sys

with open(sys.argv[1]) as f:
    sequence = f.read().strip()
print(sequence.count('A')), sequence.count('C'), sequence.count('G'), sequence.count('T'))