import os
from pathlib import Path
import sys
import argparse
from rich import print as rprint


def quit_tool(exitcode):
    if exitcode != 0:
        rprint("\n", end="")
        rprint(
            "[bold red]This run of plasmidCC has ended unexpectedly. Pease check above for any error messages"
        )
        sys.exit(1)
    else:
        rprint(
            "[bold green]plasmidCC has succesfully completed running, thanks for using plasmidCC!"
        )
        sys.exit(0)


def is_valid_dir(arg):
    specified_directory = Path(arg)
    if not specified_directory.is_dir():
        rprint(
            f"[bold red]'{specified_directory.parent}' is not an existing directory."
        )
        raise argparse.ArgumentTypeError()
    return specified_directory


def is_valid_file(arg, extensions=["fasta", "gfa"]):
    if not Path(arg).is_file():
        rprint(
            f"[bold red]'{arg}' is not an existing file. Please make sure the file exists"
        )
        raise argparse.ArgumentTypeError()
    _, file_extension = os.path.splitext(arg)
    if not file_extension[1:].lower() in extensions:
        rprint(f"[bold red]'{arg}' is not a file of type {' or '.join(extensions)}")
        raise argparse.ArgumentTypeError()
    return arg


def verify_user_db(arg):
    specified_directory: Path = Path(arg)

    if not specified_directory.exists():
        rprint(f"[bold red] Path does not exist or ")
        raise argparse.ArgumentTypeError()

    if not specified_directory.is_dir():
        rprint(f"[bold red] Path is not a directory")
        raise argparse.ArgumentTypeError()

    if specified_directory.suffixes:
        rprint(
            f"[bold red]Please remove any file extensions from your database directory input ({directory.name})"
        )
        raise argparse.ArgumentTypeError()

    if not any(specified_directory.glob("*.cf")):
        rprint(
            f"[bold red]Centrifuge database files do not exist in path '{specified_directory.parent.resolve()}'"
        )
        rprint("[bold red]Please make sure everything is spelled correctly")
        raise argparse.ArgumentTypeError()
    else:
        return specified_directory


# Database names for embedded species
dbnames = {
    "General": "general_plasmid_db",
    "Escherichia_coli": "chromosome_plasmid_db",
    "Enterococcus_faecium": "E_faecium_c_plasmid_db",
    "Enterococcus_faecalis": "E_faecalis_c_plasmid_db",
    "Salmonella_enterica": "S_enterica_plasmid_db",
    "Staphylococcus_aureus": "S_aureus_plasmid_db",
    "Acinetobacter_baumannii": "A_baumannii_plasmid_db",
    "Klebsiella_pneumoniae": "K_pneumoniae_plasmid_db",
}
speciesopts = dbnames.keys()


def check_species(arg):
    if arg not in speciesopts:
        rprint(f"[bold red]'{arg}' is not a recognised species")
        rprint(
            "[bold red]Use plasmidCC with the --speciesopts flag for a list of all supported species"
        )
        raise argparse.ArgumentTypeError()
    return arg


def delete_file(file_path: Path):
    if file_path.exists():
        file_path.unlink()
    else:
        raise FileNotFoundError


def delete_empty_dir(directory_path: Path):
    if directory_path.exists():
        if not any(directory_path.iterdir()):
            directory_path.rmdir()
    else:
        raise FileNotFoundError


def cleanup_intermediary_files(out_directory: Path, identifier):
    delete_file(out_directory / f"{identifier}_summary.txt")
    delete_file(out_directory / f"{identifier}_filtered.fasta")
    delete_file(out_directory / f"{identifier}_centrifuge_results.txt")
    delete_file(out_directory / "logs" / "centrifuge_log.txt")
    delete_empty_dir(out_directory / "logs")


def cleanup_all_files(out_directory: Path, identifier):
    cleanup_intermediary_files(out_directory, identifier)
    delete_file(out_directory / f"{identifier}_plasmids.fasta")
    delete_file(out_directory / f"{identifier}_centrifuge_classified.txt")
    delete_file(out_directory / f"{identifier}_gplas.tab")
