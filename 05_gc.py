import sys
with open(sys.argv[1]) as f:
    records = f.read().strip().split('>')[1:]
bestname = ""
bestscore = 0
for record in records:
    lines = record.splitlines()
    name = lines[0]
    sequence = "".join(lines[1:])
    score = (sequence.count('G')+sequence.count('C'))/len(sequence)*100
    if score > bestscore:
        bestscore = score
        bestname = name
print(f"{bestname}\n{bestscore:.6f}")