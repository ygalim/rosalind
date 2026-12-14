import sys
from utils import transcribe

with open(sys.argv[1]) as f:
    dna = f.read().strip()

print(transcribe(dna))