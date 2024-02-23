import subprocess
import shutil
import os
from rich import print as rprint
from utils import quit_tool


def run(fastaname, outdir, cent_db_path, threads, inname):
    summary = os.path.join(outdir, f"{inname}_summary.txt")
    results = os.path.join(outdir, f"{inname}_centrifuge_results.txt")
    if shutil.which('centrifuge'):
        cmd = f"centrifuge -f --threads {threads} -x {cent_db_path} -U {fastaname} -k 1000 --report-file {summary} -S {results}"
        try:                                             # TODO find a way to suppress centrifuge print statements
            subprocess.run(cmd, shell=True, check=True)  # capture_output / stdout work for other subprocess.run() cases but not for centrifuge???? 
        except subprocess.CalledProcessError as e:
            rprint("[bold red]Centrifuge has run into an error!")
            quit_tool(e.returncode)
    else:
        rprint("[bold red]Centrifuge is not installed, please verify your installation.")
        quit_tool(-1)
