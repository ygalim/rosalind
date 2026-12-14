import sys
from utils import parse_fasta

fasta = parse_fasta(sys.argv[1])

bestscore = 0.0
bestname = None

for name, seq in fasta.items():
    score = (seq.count('G')+seq.count('C'))/len(seq)*100
    if score > bestscore:
        bestscore = score
        bestname = name
print(f"{bestname}\n{bestscore:.6f}")