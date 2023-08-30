import os
import urllib3
import tarfile

database_urls = {
    "chromosome_plasmid_db": "https://zenodo.org/record/1311641/files/chromosome_plasmid_db.tar.gz"
}

def download(cent_db_name, centrifuge_db_path):
    print(f"Downloading the database {cent_db_name} into {centrifuge_db_path}")
    database_url = database_urls[cent_db_name]
    tarpath = os.path.join(centrifuge_db_path,f"{cent_db_name}.3.cf")
    http = urllib3.PoolManager()

    with http.request('GET',database_url,preload_content=False) as response:
        if response.status == 200:
            print(os.path.abspath(os.path.dirname(__file__)))

            with open(tarpath,'wb') as out_file:
                for chunk in response.stream(8192):
                    out_file.write(chunk)
            print("Finished downloading")
        else:
            print(f"Downloading failed with error code {response.status}")
    with tarfile.open(tarpath, 'r:gz') as tar:
        tar.extractall(path=centrifuge_db_path)
    print("Extracted")
    os.remove(tarpath)

