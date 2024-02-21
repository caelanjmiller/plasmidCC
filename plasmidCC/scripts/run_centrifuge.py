import subprocess
import shutil
import os


def run(fastaname, outdir, cent_db_path, threads, inname):
    summary = os.path.join(outdir, f"{inname}_summary.txt")
    results = os.path.join(outdir, f"{inname}_centrifuge_results.txt")
    if shutil.which("centrifuge"):
        cmd = f"centrifuge -f --threads {threads} -x {cent_db_path} -U {fastaname} -k 1000 --report-file {summary} -S {results}"
        try:
            return subprocess.call(cmd, shell=True)
        except subprocess.CalledProcessError as e:
            print("Centrifuge has run into an error!")
            return e.returncode
    else:
        print("Centrifuge is not installed, please verify your installation.")  # TODO add rich print
