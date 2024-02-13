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

#snkdir = f"{pkgdir}/snakefiles"
scriptdir = f"{pkgdir}/scripts"

# Database names for embedded species
speciesopts = ['General','Escherichia coli','Enterococcus faecium','Enterococcus faecalis','Salmonella enterica','Staphylococcus aureus','Acinetobacter baumannii','Klebsiella pneumoniae']
dbnames = {'General':'general_plasmid_db',
           'Escherichia coli':"chromosome_plasmid_db",
           'Enterococcus faecium':"E_faecium_c_plasmid_db",
           'Enterococcus faecalis':"E_faecalis_c_plasmid_db",
           'Salmonella enterica':"S_enterica_plasmid_db",
           'Staphylococcus aureus':"S_aureus_plasmid_db",
           'Acinetobacter baumannii':'A_baumannii_plasmid_db',
           'Klebsiella pneumoniae':'K_pneumoniae_plasmid_db'
          }
#TODO: this path is never used?
default_db_path = f"{scriptdir}/databases/centrifuge"


class PriorityPrinting(argparse.Action):
    def __call__(self, parser, namespace, values, option_string=None):
        if option_string == "-h" or option_string == "--help":
            parser.print_help()
        elif option_string == "-v" or option_string == "--version":
            print(f"plasmidCC version {VERSION}")    
        parser.exit()


def main(args = sys.argv[1:]):
    """
    Main function creates an argument parser for CLI running. It checks input files and runs the plasmidCC main functionalities.
    """
    parser = argparse.ArgumentParser(description='PlasmidCC: a centrifuge based plasmid prediction tool',formatter_class=argparse.ArgumentDefaultsHelpFormatter,add_help=False)
    parser.register('action','printing',PriorityPrinting)

    # argument group for general parameters
    inputgroup = parser.add_argument_group("General")
    inputgroup.add_argument('-i','--input',type=utils.is_valid_file, required=True, help="input .fasta or .gfa file.")
    #TODO default db_path should be "{pkgdir}/databases"?
    inputgroup.add_argument('-p','--centrifuge_db_path',type=utils.is_valid_dir, default='.', help="Output name used in the gplas files")
    inputgroup.add_argument('-o','--output',type=utils.is_valid_dir, default = ".")
    
    # User can either select embedded species or own supplied db
    databasegroup = inputgroup.add_mutually_exclusive_group(required=True)
    databasegroup.add_argument('-s','--species',type=str, help="Select one of: [list] or General",choices=speciesopts)
    databasegroup.add_argument('-d','--centrifuge_db_name',default='unnamed', help="Output name used in the gplas files")
    
    # Customizable parameters in argument group
    paramgroup = parser.add_argument_group("Parameters")
    paramgroup.add_argument('-l','--length',type=int, default=1000, help="Select one of: [list] or General")
    paramgroup.add_argument('-t','--threads',type=int, default=8, help="Output name used in the gplas files")
    paramgroup.add_argument('-D','--download',action='store_true')
    paramgroup.add_argument('-n','--name',type=str, default="plasmidCC_run")
    paramgroup.add_argument('-g','--gplas', action='store_true')
    paramgroup.add_argument('-f','--force', action='store_true')
    
    infogroup = parser.add_argument_group("Info")
    infogroup.add_argument('-h','--help',action='printing',nargs=0,help="Prints this message")
    infogroup.add_argument('-v','--version',action='printing',nargs=0,help="Prints plasmidCC version")
    args = parser.parse_args()

    # Checks if user supplied db or species name and if exists
    if args.species:
        cent_db_name = dbnames[args.species]
    elif args.centrifuge_db_name:
        cent_db_name = args.centrifuge_db_name
        cent_db_name = utils.verify_user_db(cent_db_name)
    
    # Establish absolute paths to database
    db_path = os.path.abspath(os.path.join(args.centrifuge_db_path, cent_db_name))
    centrifuge_db_path = os.path.abspath(args.centrifuge_db_path)
    #is_valid_file(db_path,['.3.cf'])

    # Checks if the database exists and if the user wants to explicitly download it from our Zenodo
    if not os.path.isfile(f"{centrifuge_db_path}/{cent_db_name}.3.cf") and not args.download:
        print(f"[bold red] Database {cent_db_name} is not found in path {centrifuge_db_path}. Please download the database [/bold red]")
        utils.quit_tool(-1)
    elif not os.path.isfile(f"{centrifuge_db_path}/{cent_db_name}.3.cf") and args.download and args.species:
        print(f"[bold yellow] Database {cent_db_name} is not found in path {centrifuge_db_path}. We will be downloading this database now. This might take a while... [/bold yellow]")
        download_centrifuge_db.download(cent_db_name,centrifuge_db_path)
    else: 
        print(f"[bold green] PlasmidCC will run using the database in {centrifuge_db_path} called {cent_db_name} [/bold green]")


    infilename = os.path.basename(args.input) # filename with extension

    # Check if the user specified a run name or to use file name data
    if args.name:
        inname = args.name
        _, informat = os.path.splitext(infilename)
    else:
        inname, informat = os.path.splitext(infilename) # filename and extension

    outdir = os.path.abspath(os.path.join(f"{args.output}",f"{inname}"))
    print(f"[bold green] Files will be stored in {outdir} [/bold green]")

    if not os.path.isdir(outdir):
        os.makedirs(outdir)
        os.makedirs(f"{outdir}/logs")
    elif not os.path.isdir(f"{outdir}/logs"):
        os.makedirs(f"{outdir}/logs")

    fastaname  = os.path.join(outdir, f"{inname}.fasta")
    # Extract nodes from gfa file 
    # TODO: add normal fasta functionality for plasmidCC
    print("[bold yellow] Extracting assembly graph nodes... [/bold yellow]",end="\r")
    sequence_map = extract_nodes.extract_nodes(args.input, outdir, inname, informat,args.length)
    print("[bold green] Graph node Extraction complete [/bold green]")
    # Run centrifuge

    # If centrifuge isn't done, run it
    if not os.path.isfile(f"{outdir}/{inname}_centrifuge_results.txt"):
        print("[bold yellow] Running centrifuge... [/bold yellow]",end="\r")
        run_centrifuge.run(fastaname,outdir,db_path,args.threads,inname)
        print("[bold green] Running centrifuge complete!             [/bold green]")
    else:
        print("[bold yellow] Centrifuge files are already present. Are you sure all input is correct? [/bold yellow]")
#TODO the above else:print statement is only a warning? the workflow keeps going. Is this intended?
    # Transform centrifuge output
    print("[bold yellow] Processing centrifuge data... [/bold yellow]", end="\r")
    wide_counts = process_centrifuge.process(outdir,inname,outdir)
    print("[bold green] Centrifuge data is extracted! [/bold green]")

    # Gather results/ gplas parsing
    if args.gplas:
        print("[bold yellow] gplas data is being extracted... [/bold yellow]",end="\r")
        process_centrifuge.extract_gplas(wide_counts, sequence_map, outdir,inname)
        print("[bold green] gplas data is succesfully extracted! [/bold green]")
    # Write plasmid contigs

    utils.quit_tool(0)


if __name__ == "__main__":
    main()
