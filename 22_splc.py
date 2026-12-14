import sys
from utils import transcribe, translate, parse_fasta

sequences = list(parse_fasta(sys.argv[1]).values())

spliced = sequences[0]
for intron in sequences[1:]:
    spliced = spliced.replace(intron, "")

print(translate(transcribe(spliced)))