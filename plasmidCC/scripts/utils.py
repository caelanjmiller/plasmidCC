import argparse
import os
from rich import print
def quit_tool(exitcode):
    if exitcode != 0:
        print("[bold red] This run of plasmidCC has ended unexpectedly [/bold red]")
        exit(1)
    else:
        print("[bold green] plasmidCC has succesfully completed running, thanks for using plasmidCC!")
        exit(0)

def is_valid_dir(arg):
    if not os.path.isdir(arg):
        print(f"[bold red]'{arg}' is not an existing directory, and I'm afraid to create it [/bold red]")
        raise argparse.ArgumentTypeError()
    return(arg)
def is_valid_file(arg,extensions=['fasta','gfa']):
    if not os.path.isfile(arg):
        print(f"[bold red]'{arg}' is not an existing file. Please make sure the file exists[/bold red]")
        raise argparse.ArgumentTypeError()
    _, file_extension = os.path.splitext(arg)
    if not file_extension[1:].lower() in extensions:
        print(f"[bold red]'{arg}' is not a file of type {' or '.join(extensions)}[/bold red]")
        raise argparse.ArgumentTypeError()
    return(arg)


def verify_user_db(dbname):
    filename = os.path.basename(dbname)
    basename, file_extension = os.path.splitext(filename)
    if file_extension == "":
        return(basename)
    elif file_extension != ".cf":
        print(f"[bold red] The database file you provided ({filename}) is not of a valid format [/bold red]")
        quit_tool(-1)
    else:
        basename, _ = os.path.splitext(basename)
        return(basename)