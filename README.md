# Rosalind Bioinformatics Solutions

## Project Structure

* `utils.py` — Reusable bioinformatics helper module containing:
  * `parse_fasta(file)` — Parses multi-record FASTA files into a `{header: sequence}` dictionary.
  * `transcribe(dna_sequence)` — Converts a DNA string into RNA (`T` → `U`).
  * `translate(rna_sequence)` — Translates an RNA string into an amino acid sequence using the standard genetic code.
* `02_transcription.py`, `05_gc.py`, `08_prot.py`, `22_splc.py` — Standalone CLI scripts solving individual Rosalind problems by importing from `utils.py`.