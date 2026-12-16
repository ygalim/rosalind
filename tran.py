import sys
from utils import parse_fasta

sequences = list(parse_fasta(sys.argv[1]).values())

transitions = 0
transversions = 0

for a, b in zip(sequences[0], sequences[1]):
    if a ==  b:
        continue
    elif (a, b) in {("A", "G") , ("T", "C") , ("G", "A") , ("C", "T")}:
        transitions += 1
    else:
        transversions += 1

print(transitions/transversions)



