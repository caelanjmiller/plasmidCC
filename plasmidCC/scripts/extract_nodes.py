import os
from Bio import SeqIO
def extract_gfa(filename,outname,minlen):
    sequences = {}
    with open(filename,'r') as gfa_file:
        for line in gfa_file:
            info = line.strip().split()
            if info[0] == "S":
                sequence_id = f">{info[0]}{info[1]}_{info[3]}_{info[4]}"
                sequence = info[2]
                sequences[sequence_id] = sequence
    return sequences
    
    

def extract_fasta(filename,outname,minlen):
    sequences = {}
    with open(filename, 'r') as fasta_file:
        for record in seqIO.parse(fasta_file,"fasta"):
            sequences[record.id] = str(record.seq)
    return sequences


def remove_short_contigs(sequences, outname, minlen):
    with open(outname,'w') as fasta_file:
        for s in sequences.keys():
            if len(sequences[s]) > minlen:
                fasta_file.write(f"{s}\n")
                fasta_file.write(f"{sequences[s]}\n")

def extract_nodes(filename,outdir,inname,informat,minlen):
    outname = os.path.join(outdir, f"{inname}.fasta")
    informat = informat.strip(".")
    if informat == "gfa":
        sequences = extract_gfa(filename,outname,minlen)
    elif informat == "fasta":
        sequences = extract_fasta()
    else:
        print("The selected format is invalid")
    remove_short_contigs(sequences,outname,minlen)
    return sequences

