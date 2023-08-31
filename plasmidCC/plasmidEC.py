#!/user/bin/python
import os
import argparse
import sys
from scripts import extract_nodes
from scripts import download_centrifuge_db
from scripts import run_centrifuge
from scripts import process_centrifuge
#import scripts.extract_nodes
#from scripts.download_centrifuge_db import download
#import scripts.run_centrifuge
#import scripts.process_centrifuge
# Directories
pkgdir = os.path.dirname(__file__)
#snkdir = f"{pkgdir}/snakefiles"
scriptdir = f"{pkgdir}/scripts"
speciesopts = ['General','Escherichia coli','Enterococcus faecium','Enterococcus faecalis','Salmonella enterica','Staphylococcus aureus']
dbnames = {'General':1,
           'Escherichia coli':"chromosome_plasmid_db",
           'Enterococcus faecium':3,
           'Enterococcus faecalis':4,
           'Salmonella enterica':5,
           'Staphylococcus aureus':6,
          }

default_db_path = f"{scriptdir}/databases/centrifuge"
#******************************#
#*                            *#
#* Command line parsing       *#
#*                            *#
#******************************#

class PriorityPrinting(argparse.Action):
    def __call__(self, parser, namespace, values, option_string=None):
        if option_string == "-h" or option_string == "--help":
            parser.print_help()
        elif option_string == "-v" or option_string == "--version":
            print(f"plasmidEC version {VERSION}")    
        parser.exit()
def quit_tool():
    print("This run of plasmidECQ has ended")
    exit(1)

def is_valid_dir(arg):
    if not os.path.isdir(arg):
        raise argparse.ArgumentTypeError(f"'{arg}' is not an existing directory, and I'm afraid to create it")
    return(arg)
def is_valid_file(arg,extensions=['fasta','gfa']):
    if not os.path.isfile(arg):
        raise argparse.ArgumentTypeError(f"'{arg}' is not an existing file. Please make sure the file exists")
    _, file_extension = os.path.splitext(arg)
    if not file_extension[1:].lower() in extensions:
        raise argparse.ArgumentTypeError(f"'{arg}' is not a file of type {' or '.join(extensions)}")
    return(arg)




def main(args = sys.argv[1:]):
    #create a function to pass float ranges
    parser = argparse.ArgumentParser(description='gplas: A tool for binning plasmid-predicted contigs into individual predictions.',formatter_class=argparse.ArgumentDefaultsHelpFormatter,add_help=False)
    parser.register('action','printing',PriorityPrinting)
    parser.add_argument('-i','--input',type=is_valid_file, required=True, help="input .fasta or .gfa file.")
    parser.add_argument('-s','--species',type=str, required=True, help="Select one of: [list] or General",choices=speciesopts)
    parser.add_argument('-l','--length',type=int, default=1000, help="Select one of: [list] or General")
    parser.add_argument('-t','--threads',type=int, default=8, help="Output name used in the gplas files")
    parser.add_argument('-p','--centrifuge_db_path',type=is_valid_dir, default='.', help="Output name used in the gplas files")
    #parser.add_argument('-d','--centrifuge_db_name',type=is_valid_file, default='unnamed', help="Output name used in the gplas files")
    parser.add_argument('-o','--output',type=is_valid_dir, default = ".")
    parser.add_argument('-d','--download',action='store_true')
    parser.add_argument('-n','--name',type=str, default="plasmidECQ_run")
    parser.add_argument('-g','--gplas', action='store_true')
    parser.add_argument('-f','--force', action='store_true')
    parser.add_argument('-h','--help',action='printing',nargs=0,help="Prints this message")
    parser.add_argument('-v','--version',action='printing',nargs=0,help="Prints plasmidEC version")
    args = parser.parse_args()

    # Checks
    cent_db_name = dbnames[args.species]
    db_path = os.path.abspath(os.path.join(args.centrifuge_db_path, cent_db_name))
    centrifuge_db_path = os.path.abspath(args.centrifuge_db_path)
    #is_valid_file(db_path,['.3.cf'])

    if not os.path.isfile(f"{centrifuge_db_path}/{cent_db_name}.3.cf") and not args.download:
        print(f"Database {cent_db_name} is not found in path {centrifuge_db_path}. Please download the database")
        quit_tool()
    elif not os.path.isfile(f"{centrifuge_db_path}/{cent_db_name}.3.cf") and args.download:
        print(f"Database {cent_db_name} is not found in path {centrifuge_db_path}. We will be downloading this database now. This might take a while...")
        download_centrifuge_db.download(cent_db_name,centrifuge_db_path)
    else: 
        print(f"PlasmidEC will run on species {args.species} using the database in {centrifuge_db_path} called {cent_db_name}")


    # Create logs directory in output dir
    infilename = os.path.basename(args.input) # filename with extension
    inname, informat = os.path.splitext(infilename) # filename and extension
    outdir = os.path.abspath(os.path.join(f"{args.output}",f"{inname}"))
    print(f"Files will be stored in {outdir}")
    if not os.path.isdir(outdir):
        os.makedirs(outdir)
        os.makedirs(f"{outdir}/logs")
    elif not os.path.isdir(f"{outdir}/logs"):
        os.makedirs(f"{outdir}/logs")


    print(inname,informat)
    fastaname  = os.path.join(outdir, f"{inname}.fasta")
    # Extract nodes
    sequence_map = extract_nodes.extract_nodes(args.input, outdir, inname, informat,args.length)

    # Run centrifuge
    if not os.path.isfile(f"{outdir}/{inname}_centrifuge_results.txt"):
        run_centrifuge.run(fastaname,outdir,db_path,args.threads,inname)

    # Transform centrifuge output
    wide_counts = process_centrifuge.process(outdir,inname,outdir)


    # Gather results/ gplas parsing
    if args.gplas:
        process_centrifuge.extract_gplas(wide_counts, sequence_map, outdir,inname)

    # Write plasmid contigs


if __name__ == "__main__":
    main()
