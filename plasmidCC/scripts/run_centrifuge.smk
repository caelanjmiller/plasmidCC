input_file = config['input_file']
output_dir = config['output_dir']
threads = config['threads']
db_path = config['db_path']


rule all:
    input:
        f"{output_dir}/extended_results.txt",
        f"{output_dir}/summary.txt"

rule run_centrifuge:
    input:
        f"{input_file}",
    output:
        f"{output_dir}/extended_results.txt",
        f"{output_dir}/summary.txt"
    conda:
        "../envs/centrifuge.yaml"
    params:
        db=f"{db_path}",
        threads=f"{threads}"
    shell:
        """
        centrifuge -f --threads {params.threads} -x {params.db} -U {input[0]} -k 1000 --report-file {output[1]} -S {output[0]}
        """
        
        
