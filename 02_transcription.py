import sys
with open(sys.argv[1]) as f:
    dna_sequence = f.read().strip()
rna_sequence = dna_sequence.replace('T', 'U')
print(rna_sequence)
