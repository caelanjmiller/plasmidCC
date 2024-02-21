import os
from Bio.SeqIO.FastaIO import SimpleFastaParser


def extract_gfa(filename, outname, minlen):
    '''
    Opens gfa file, checks for segments (S) and parses to fasta.
    Returns dictionary of sequence headers and their sequence
    '''
    sequences = {}
    with open(filename, 'r') as gfa_file:
        for line in gfa_file:
            info = line.strip().split()
            if info[0] == "S":
                if len(info) == 5:
                    sequence_id = f">{info[0]}{info[1]}_{info[3]}_{info[4]}"
                    sequence = info[2]
                else:
                    # sometimes the sequence field is empty (0 length). Replace by N. Will be removed
                    sequence_id = f">{info[0]}{info[1]}_{info[2]}_{info[3]}"
                    sequence = "N"

                sequences[sequence_id] = sequence

    return sequences


# TODO use the same terms in extract_fasta nad extract_gfa: header/sequence_id | seq/sequence
def extract_fasta(filename, outname, minlen):
    """
    creates dictionary with fasta headers and sequences
    """
    sequences = {}
    with open(filename, 'r') as fasta_file:
        for header, seq in SimpleFastaParser(fasta_file):
            sequences[f">{header}"] = str(seq)
    return sequences


def remove_short_contigs(sequences, outname, minlen):
    """
    Takes dictionary with fasta headers and sequences. Filters for sequence length
    and writes to fasta output
    """
    with open(outname, 'w') as fasta_file:
        for s in sequences.keys():
            if len(sequences[s]) > minlen:
                fasta_file.write(f"{s}\n")
                fasta_file.write(f"{sequences[s]}\n")


def extract_nodes(filename, outdir, inname, informat, minlen):
    """
    main function checks if the format is a legitimate sequence format.
    Calls the extraction functions and the writing/filtering function
    """
    outname = os.path.join(outdir, f"{inname}.fasta")
    informat = informat.strip(".")
    if informat == "gfa":
        sequences = extract_gfa(filename, outname, minlen)
    elif informat == "fasta":
        sequences = extract_fasta(filename, outname, minlen)
    else:
        print("The selected format is invalid")
    remove_short_contigs(sequences, outname, minlen)
    return sequences
