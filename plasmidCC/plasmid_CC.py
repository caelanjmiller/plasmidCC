import plasmidCC.scripts.extract_nodes as extract_nodes
import plasmidCC.scripts.download_centrifuge_db as download_centrifuge_db
import plasmidCC.scripts.run_centrifuge as run_centrifuge
import plasmidCC.scripts.process_centrifuge as process_centrifuge
import plasmidCC.scripts.utils as utils
import os
import argparse
import sys
from rich import print
from plasmidCC.version import version as VERSION

# Directories
# Current installed directory
pkgdir = os.path.dirname(__file__)
default_db_dir = f"{pkgdir}/databases"


class PriorityPrinting(argparse.Action):
    def __call__(self, parser, namespace, values, option_string=None):
        if option_string == "-h" or option_string == "--help":
            parser.print_help()
        elif option_string == "-v" or option_string == "--version":
            print(f"plasmidCC version {VERSION}")
        elif option_string == "--speciesopts":
            for species in utils.speciesopts:
                print(species)
        parser.exit()


def main(args=sys.argv[1:]):
    """
    Main function creates an argument parser for CLI running. It checks input files and runs the plasmidCC main functionalities.
    """
    parser = argparse.ArgumentParser(description='PlasmidCC: a centrifuge based plasmid prediction tool',
                                     formatter_class=argparse.ArgumentDefaultsHelpFormatter,
                                     add_help=False)
    parser.register('action', 'printing', PriorityPrinting)

    # argument group for general parameters
    inputgroup = parser.add_argument_group("General")
    inputgroup.add_argument('-i', '--input', type=utils.is_valid_file, required=True, help="input .fasta or .gfa file.")
    inputgroup.add_argument('-o', '--output', type=utils.is_valid_dir, default=".", help="Output directory")
    inputgroup.add_argument('-n', '--name', type=str, default="plasmidCC_run", help="Name prefix for output files")

    # User can either select embedded species or own supplied db
    databasegroup = inputgroup.add_mutually_exclusive_group(required=True)
    databasegroup.add_argument('-s', '--species', type=utils.check_species, help="Select an embedded species database. Use --speciesopts for a list of all supported species")
    #databasegroup.add_argument('-d', '--centrifuge_db_name', default='unnamed', help="File name of custom centrifuge database")
    
    databasegroup.add_argument('-p', '--centrifuge_db_path', type=str, help="File path to custom centrifuge database")

    # Customizable parameters in argument group
    paramgroup = parser.add_argument_group("Parameters")
    paramgroup.add_argument('-l', '--length', type=int, default=1000, help="Minimum sequence length")
    paramgroup.add_argument('-t', '--threads', type=int, default=8, help="Number of alignment threads to launch")

    othergroup = parser.add_argument_group("Other")
    othergroup.add_argument('-D', '--download', action='store_true', help="Download selected embedded database if not present in path")
    othergroup.add_argument('-g', '--gplas', action='store_true', help="Format output to be compatible with gplas")
    #othergroup.add_argument('--silent', action='store_true', help="Suppress verbose print statements")

    infogroup = parser.add_argument_group("Info")
    infogroup.add_argument('--speciesopts', action='printing', nargs=0, help="Prints a list of all supported species for the -s flag")
    infogroup.add_argument('-h', '--help', action='printing', nargs=0, help="Prints this message")
    infogroup.add_argument('-v', '--version', action='printing', nargs=0, help="Prints plasmidCC version")
    args = parser.parse_args()

    # Establish absolute path to database
    if args.species:
        cent_db_name = utils.dbnames[args.species]
        cent_db_dir = os.path.abspath(default_db_dir)

    elif args.centrifuge_db_path:
        cent_db_name = utils.verify_user_db(args.centrifuge_db_path)
        cent_db_dir = os.path.abspath(os.path.dirname(args.centrifuge_db_path))

    cent_db_path = os.path.abspath(os.path.join(cent_db_dir, cent_db_name))
    #is_valid_file(cent_db_path,['.3.cf'])

    # Checks if the database exists and if the user wants to explicitly download it from our Zenodo
    if not os.path.isfile(f"{cent_db_dir}/{cent_db_name}.3.cf") and not args.download:
        print(f"[bold red]Database '{cent_db_name}' is not found in path {cent_db_dir}[/bold red]")
        print("[bold red]Please include the -D flag if you wish to download this database[/bold red]")
        utils.quit_tool(-1)
    elif not os.path.isfile(f"{cent_db_dir}/{cent_db_name}.3.cf") and args.download and args.species:
        print(f"[bold yellow]Database '{cent_db_name}' is not found in path {cent_db_dir}[/bold yellow]")
        print("[bold yellow]We will be downloading this database now. This might take a while...[/bold yellow]")
        download_centrifuge_db.download(cent_db_name, cent_db_dir)
    else:
        print(f"[bold green]PlasmidCC will run using the database '{cent_db_name}' in path {cent_db_dir}[/bold green]")
    # TODO add branch for custom database not found? big statement: if species-> do above, if custom_db-> do below # Add below?
    # or just reorder the elifs above?:
        # 1) notfound+D+species --> download it
        # 2) notfound --> error: not found, please download it
        # 3) all is good? run it

    infilename = os.path.basename(args.input)  # filename with extension

    # Check if the user specified a run name or to use file name data
    if args.name:
        inname = args.name
        _, informat = os.path.splitext(infilename)
    else:  #TODO does this 'else' get triggered if args.name has a default value?
        inname, informat = os.path.splitext(infilename)  # filename and extension

    outdir = os.path.abspath(os.path.join(f"{args.output}", f"{inname}"))
    print(f"[bold green]Files will be stored in {outdir}[/bold green]")

    if not os.path.isdir(outdir):
        os.makedirs(outdir)
        os.makedirs(f"{outdir}/logs")
    elif not os.path.isdir(f"{outdir}/logs"):
        os.makedirs(f"{outdir}/logs")

    fastaname = os.path.join(outdir, f"{inname}.fasta")
    # TODO this print message is wrong if the input is fasta
    # Extract nodes from gfa file
    print("[bold yellow]Extracting assembly graph nodes...[/bold yellow]", end="\r")
    sequence_map = extract_nodes.extract_nodes(args.input, fastaname, informat, args.length)
    print("[bold green]Assembly graph node extraction complete[/bold green]")
    # Run centrifuge

    # If centrifuge isn't done, run it
    if not os.path.isfile(f"{outdir}/{inname}_centrifuge_results.txt"):
        print("[bold yellow]Running centrifuge...[/bold yellow]", end="\r")
        run_centrifuge.run(fastaname, outdir, cent_db_path, args.threads, inname)
        print("[bold green]Running centrifuge complete![/bold green]")
    else:
        print("[bold yellow]Centrifuge output files are already present. Are you sure all input is correct?[/bold yellow]")
    # TODO the above else:print statement is only a warning? the workflow keeps going. Is this intended? add a quit_tool(-1)?
    # Transform centrifuge output
    print("[bold yellow]Processing centrifuge data...[/bold yellow]", end="\r")
    wide_counts = process_centrifuge.process(outdir, inname, outdir)
    print("[bold green]Centrifuge data is extracted![/bold green]")

    # Gather results/ gplas parsing
    if args.gplas:
        print("[bold yellow]gplas data is being extracted...[/bold yellow]", end="\r")
        process_centrifuge.extract_gplas(wide_counts, sequence_map, outdir, inname)
        print("[bold green]gplas data is succesfully extracted![/bold green]")
    # Write plasmid contigs

    utils.quit_tool(0)


if __name__ == "__main__":
    main()
