import subprocess
import shutil
import os

def run(infile, outfile, dbpath, threads,inname):
    filedir = os.path.abspath(os.path.dirname(__file__))
    snakefile = os.path.join(filedir,"run_centrifuge.smk")
    if shutil.which("snakemake"):
        cmd = f"snakemake --snakefile {snakefile} --use-conda -j1 --config input_file={infile} output_dir={outfile} threads={threads} db_path={dbpath} inname={inname}"
        try:
            return(subprocess.call(cmd, shell=True))
        except subprocess.CalledProcessError as e:
            print("Centrifuge has run into an error!")
            return(e.returncode)
    else:
        print("Snakemake is not installed, please verify your installation.")
