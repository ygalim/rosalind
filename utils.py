#Codone Table
rawcodons = """ UUU F      CUU L      AUU I      GUU V
    UUC F      CUC L      AUC I      GUC V
    UUA L      CUA L      AUA I      GUA V
    UUG L      CUG L      AUG M      GUG V
    UCU S      CCU P      ACU T      GCU A
    UCC S      CCC P      ACC T      GCC A
    UCA S      CCA P      ACA T      GCA A
    UCG S      CCG P      ACG T      GCG A
    UAU Y      CAU H      AAU N      GAU D
    UAC Y      CAC H      AAC N      GAC D
    UAA Stop   CAA Q      AAA K      GAA E
    UAG Stop   CAG Q      AAG K      GAG E
    UGU C      CGU R      AGU S      GGU G
    UGC C      CGC R      AGC S      GGC G
    UGA Stop   CGA R      AGA R      GGA G
    UGG W      CGG R      AGG R      GGG G """
rawcodons = rawcodons.split()
codon_table = {rawcodons[i]: rawcodons[i + 1] for i in range(0, len(rawcodons), 2)}


#Transcription
def transcribe(dna_sequence: str) -> str:
    rna_sequence = dna_sequence.replace('T', 'U')
    return rna_sequence


#Translation
def translate(rna_sequence : str) -> str :
    protein = ""

    for i in range(0, len(rna_sequence), 3):
        codon = rna_sequence[i:i + 3]
        if codon_table[codon] == "Stop":
            break
        protein = protein + codon_table[codon]

    return protein


#FASTA
def parse_fasta(file : str) -> dict[str , str] :
    with open(file) as f:
        records = f.read().strip().split('>')[1:]

    fasta_dict = {}
    for record in records:
        lines = record.splitlines()
        name = lines[0]
        sequence = "".join(lines[1:])
        fasta_dict[name] = sequence

    return fasta_dict