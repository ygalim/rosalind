import sys

with open(sys.argv[1]) as f:
    sequence = f.read().strip()
reverse = sequence[::-1]
transcription = str.maketrans({'A': 'T', 'T': 'A', 'G': 'C', 'C': 'G'})
complement = reverse.translate(transcription)
print(complement)