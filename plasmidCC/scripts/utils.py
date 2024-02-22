import argparse
import os
import sys
from rich import print as rprint


def quit_tool(exitcode):
    if exitcode != 0:
        rprint('\n', end='')
        rprint("[bold red]This run of plasmidCC has ended unexpectedly. Pease check above for any error messages")
        sys.exit(1)
    else:
        rprint("[bold green]plasmidCC has succesfully completed running, thanks for using plasmidCC!")
        sys.exit(0)


def is_valid_dir(arg):
    if not os.path.isdir(arg):
        rprint(f"[bold red]'{arg}' is not an existing directory, and I'm afraid to create it")
        raise argparse.ArgumentTypeError()
    return arg


def is_valid_file(arg, extensions=['fasta', 'gfa']):
    if not os.path.isfile(arg):
        rprint(f"[bold red]'{arg}' is not an existing file. Please make sure the file exists")
        raise argparse.ArgumentTypeError()
    _, file_extension = os.path.splitext(arg)
    if not file_extension[1:].lower() in extensions:
        rprint(f"[bold red]'{arg}' is not a file of type {' or '.join(extensions)}")
        raise argparse.ArgumentTypeError()
    return arg


def verify_user_db(dbname):  # TODO aks why we accept extension == ""; shouldnt it always be .cf?
    filename = os.path.basename(dbname)
    basename, file_extension = os.path.splitext(filename)
    if file_extension == "":
        return basename
    elif file_extension != ".cf":
        rprint(f"[bold red]The database file you provided ({filename}) is not of a valid format")
        quit_tool(-1)
    else:
        basename, _ = os.path.splitext(basename)
        return basename


# Database names for embedded species
dbnames = {'General':'general_plasmid_db',
           'Escherichia_coli':'chromosome_plasmid_db',
           'Enterococcus_faecium':'E_faecium_c_plasmid_db',
           'Enterococcus_faecalis':'E_faecalis_c_plasmid_db',
           'Salmonella_enterica':'S_enterica_plasmid_db',
           'Staphylococcus_aureus':'S_aureus_plasmid_db',
           'Acinetobacter_baumannii':'A_baumannii_plasmid_db',
           'Klebsiella_pneumoniae':'K_pneumoniae_plasmid_db'}
speciesopts = dbnames.keys()
def check_species(arg):
    if arg not in speciesopts:
        rprint(f"[bold red]'{arg}' is not a recognised species")
        rprint("[bold red]Use plasmidCC with the --speciesopts flag for a list of all supported species")
        raise argparse.ArgumentTypeError()
    return arg
