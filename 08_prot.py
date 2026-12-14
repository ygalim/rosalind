import sys
from utils import codon_table
from utils import translate

with open(sys.argv[1]) as f:
    rna = f.read().strip()
    
print(translate(rna))