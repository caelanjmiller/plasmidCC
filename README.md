# PlasmidCC

PlasmidCC is a Centrifuge based plasmid classification tool.

PlasmidCC predicts the origin of contigs (plasmid or chromosome).

PlasmidCC is a generalization of [PlasmidEC](https://gitlab.com/mmb-umcu/plasmidEC), which uses multiple classification tools to classify plasmids in _E. coli_ isolates.
## Table of contents
* [Quick start guide](#quickstart)
* [Requirements](#requirements)
* [Supported tools](#supported-tools)
* [Installation](#installation)
* [Usage](#usage)
    * [Input](#input)
    * [Quick usage](#quick-usage)
    * [Compatibility with gplas](#compatibility-with-gplas)
    * [Other species](#other-species)
    * [All options](#all-options)   
* [Output files](#output-files)
* [Acknowledgements](#acknowledgements)
* [Developer notes](#developer-notes)

## Quick start guide

A quick explanation and starting guide for plasmidCC:
PlasmidCC requires a .gfa file as input (.fasta files are not implemented yet, but most of the code is there). 
The tool will extract the sequences from the gfa file and will use snakemake and conda to run centrifuge on this fasta file.

To install the tool, run ``` pip install . ``` in the plasmidCC directory, where setup.py is located.

To test the tool run
```
plasmidCC -h
```

To run the test example for _E. coli_, run the following command:

```
plasmidCC -i testdata/E_coli_test.gfa -o test -n testEcoli -s "Escherichia coli" -D
```
This will take the test gfa file in `testdata/`, run plasmidCC using the "Escherichia coli" database. This database is not yet downloaded, so we include `-D` to tell the tool that we want to download the database and put it in the default datbase directory `./databases/`. We give the run the name `testEcoli`




## Requirements
A conda installation is required to run plasmidCC

## Supported tools
- [Centrifuge](https://ccb.jhu.edu/software/centrifuge)

## Installation

Create a conda environment for plasmidCC
```
conda create --name plasmidCC -c bioconda --yes python=3.10 mamba
conda activate plasmidCC
```

Clone plasmidCC from gitlab:
```
git clone https://gitlab.com/mmb-umcu/plasmidCC.git
```
Move to the new directory:
```
cd plasmidCC
```

install plasmidCC:
```
pip install .
```

Run plasmidCC:
```
plasmidCC -i testdata/E_coli_test.gfa -o test -n testEcoli -s "Escherichia coli" -D -n testEcoli
```

This will use the test gfa file as input (-i), put in in the 'test' output directory (-o) under the subdirectory named testEcoli (-n), it will look for the E coli database (-s) in the current directory and when not found, it will download it (-D). 

## Usage

### Input

As input, plasmidCC takes assembled contigs in **.fasta** format **or** an assembly graph in **.gfa** format. Such files can be obtained
with [SPAdes genome assembler](https://github.com/ablab/spades) or with [Unicycler](https://github.com/rrwick/Unicycler).

### Quick usage
Out of the box, plasmidCC can be used to predict plasmid contigs of _E. coli_, _K. pneumoniae_, _A. baumannii_, _S. enterica_, _P. aeruginosa_, _E. faecium_, _E. faecalis_ and _S. aureus_. You must specify the species using the **-s** flag. For example:

```
plasmidCC -i testdata/K_pneumoniae_test.fasta -o K_pneumoniae_test -s "Klebsiella pneumoniae"
```


### Compatibility with gplas

-[gplas](https://gitlab.com/mmb-umcu/gplas) is a tool that accurately bins predicted plasmid contigs into individual plasmids.

-By using the **-g** flag, plasmidCC provides an extra output file that can be directly used as input for gplas. 

-For optimal performance of this feature, we advise to use an assembly graph (in **.gfa** format) as an input for plasmidCC. See an example command below:

```
plasmidCC -i testdata/E_coli_test.gfa -o test -n testEcoli_gplas -s "Escherichia coli" -D -n testEcoli -g
```
The gplas-compatible output is a **tab separated** file, located at: ${output}/**gplas_format**/${file_name}_plasmid_prediction.tab. See an example below:

```
head -n 10 E_coli_gplas/gplas_format/E_coli_graph_plasmid_prediction.tab
```

| Prob\_Chromosome | Prob\_Plasmid | Prediction | Contig\_name                              | Contig\_length |
| ---------------- | ------------- | ---------- | ----------------------------------------- | -------------- |
| 1                | 0             | Chromosome | S1\_LN:i:346767\_dp:f:0.9966562474408179  | 346767         |
| 1                | 0             | Chromosome | S10\_LN:i:175297\_dp:f:0.9360667247742771 | 175297         |
| 0.33             | 0.67          | Plasmid    | S100\_LN:i:1076\_dp:f:2.530236029051145   | 1076           |
| 1                | 0             | Chromosome | S101\_LN:i:1066\_dp:f:1.9988380278126159  | 1066           |
| 1                | 0             | Chromosome | S102\_LN:i:1030\_dp:f:2.0266855175827887  | 1030           |
| 1                | 0             | Chromosome | S11\_LN:i:173576\_dp:f:1.0807318234217165 | 173576         |
| 1                | 0             | Chromosome | S12\_LN:i:165545\_dp:f:1.0925719220847394 | 165545         |
| 1                | 0             | Chromosome | S13\_LN:i:158764\_dp:f:1.074893837075452  | 158764         |
| 1                | 0             | Chromosome | S14\_LN:i:154045\_dp:f:1.0326640429970195 | 154045         |


### Other species
It is possible to use plasmidCC for other species. However, the following step will need to be completed:
- 1. A Centrifuge model for the desired species will have to be constructed. The location and name of this model is specified by using the **-p** and **-d** flags. Instructions on how to do this can be found [here](https://ccb.jhu.edu/software/centrifuge/manual.shtml#custom-database).


### All options
```
$ plasmidCC -h
usage: plasmidCC -i INPUT [-p CENTRIFUGE_DB_PATH] [-o OUTPUT]
                 (-s {General,Escherichia coli,Enterococcus faecium,Enterococcus faecalis,Salmonella enterica,Staphylococcus aureus} | -d CENTRIFUGE_DB_NAME)
                 [-l LENGTH] [-t THREADS] [-D] [-n NAME] [-g] [-f] [-h] [-v]

PlasmidCC: a centrifuge based plasmid prediction tool

General:
  -i INPUT, --input INPUT
                        input .fasta or .gfa file. (default: None)
  -p CENTRIFUGE_DB_PATH, --centrifuge_db_path CENTRIFUGE_DB_PATH
                        Output name used in the gplas files (default: .)
  -o OUTPUT, --output OUTPUT
  -s {General,Escherichia coli,Enterococcus faecium,Enterococcus faecalis,Salmonella enterica,Staphylococcus aureus}, --species {General,Escherichia coli,Enterococcus faecium,Enterococcus faecalis,Salmonella enterica,Staphylococcus aureus}
                        Select one of: [list] or General (default: None)
  -d CENTRIFUGE_DB_NAME, --centrifuge_db_name CENTRIFUGE_DB_NAME
                        Output name used in the gplas files (default: unnamed)

Parameters:
  -l LENGTH, --length LENGTH
                        Select one of: [list] or General (default: 1000)
  -t THREADS, --threads THREADS
                        Output name used in the gplas files (default: 8)
  -D, --download
  -n NAME, --name NAME
  -g, --gplas
  -f, --force

Info:
  -h, --help            Prints this message (default: None)
  -v, --version         Prints plasmidCC version (default: None)
```

## Output Files

#### ensemble_output.csv
Main table containing the predictions made by each individual classifier, the total nr. of plasmid votes and the final classification for each contig.

```
head -n 5 E_coli_test/ensemble_output.csv
```

| Contig\_name                              | Genome\_id  | RFPlasmid  | Centrifuge | Platon     | Plasmid\_count | Combined\_prediction |
| ----------------------------------------- | ----------- | ---------- | ---------- | ---------- | -------------- | -------------------- |
| S1\_LN:i:346767\_dp:f:0.9966562474408179  | test\_ecoli | chromosome | chromosome | chromosome | 0              | chromosome           |
| S10\_LN:i:175297\_dp:f:0.9360667247742771 | test\_ecoli | chromosome | chromosome | chromosome | 0              | chromosome           |
| S100\_LN:i:1076\_dp:f:2.530236029051145   | test\_ecoli | chromosome | plasmid    | plasmid    | 2              | plasmid              |
| S101\_LN:i:1066\_dp:f:1.9988380278126159  | test\_ecoli | chromosome | chromosome | chromosome | 0              | chromosome           |

#### plasmid_contigs.fasta
Sequences of all contigs predicted to originate from plasmids in FASTA format.

```
grep '>' E_coli_test/plasmid_contigs.fasta
```
```
>S100_LN:i:1076_dp:f:2.530236029051145
>S37_LN:i:27545_dp:f:2.647645845987835
>S48_LN:i:11456_dp:f:1.4507819940318725
>S49_LN:i:10551_dp:f:1.3637191943487739
>S50_LN:i:9676_dp:f:1.5011735328773061
>S51_LN:i:9084_dp:f:2.6932550771872323
>S52_LN:i:9015_dp:f:2.60828989990341
>S54_LN:i:7604_dp:f:1.4886167382316031
>S57_LN:i:5200_dp:f:1.3890819886029557
>S66_LN:i:3439_dp:f:4.183650771596276
>S68_LN:i:3023_dp:f:2.589395047594386
>S71_LN:i:2870_dp:f:2.5799908536557314
>S72_LN:i:2817_dp:f:1.0382821435571183
>S74_LN:i:2600_dp:f:0.9782899464745628
>S76_LN:i:2354_dp:f:7.237618987589864
>S79_LN:i:2186_dp:f:1.0429091447800045
>S82_LN:i:1893_dp:f:1.3296811087334817
>S83_LN:i:1690_dp:f:3.7257036197991673
>S84_LN:i:1663_dp:f:1.3388510964667213
>S90_LN:i:1457_dp:f:2.515760144942872
>S94_LN:i:1316_dp:f:4.11423204293813
>S96_LN:i:1240_dp:f:1.415327303861984
>S98_LN:i:1164_dp:f:2.8587537599848356
>S99_LN:i:1076_dp:f:1.4379818048479307
```
### all_predictions.csv
Concatenated predictions of the individual classifiers (intermediate file).

```
head -n 5 E_coli_test/all_predictions.csv
```
|                                           |            |            |               |
| ----------------------------------------- | ---------- | ---------- | ------------- |
| S7\_LN:i:209197\_dp:f:1.060027589194678   | chromosome | centrifuge | E\_coli\_test |
| S1\_LN:i:346767\_dp:f:0.9966562474408179  | chromosome | centrifuge | E\_coli\_test |
| S10\_LN:i:175297\_dp:f:0.9360667247742771 | chromosome | centrifuge | E\_coli\_test |
| S9\_LN:i:197587\_dp:f:1.094028026559923   | chromosome | centrifuge | E\_coli\_test |
| S2\_LN:i:341820\_dp:f:1.0689129784313414  | chromosome | centrifuge | E\_coli\_test |

# Developer notes
Note for developers (this note will be removed after the final release): the tool starts in plasmidCC.py and imports all other functions it needs. This plasmidCC.py file basically only contains argument parsing and input sanitation. So a quick overview of the process flow:

- `download_centrifuge_db.py` if the specified database directory doesn't contain the database files and the `-D` flag is added
- `extract_nodes.py` to extract the sequences from the gfa file (here the preliminary code lives for `.fasta` functionality)
- `run_centrifuge.py` runs snakemake on `run_centrifuge.smk`, does the actual classification
- `process_centrifuge.py` checks the classification results, adds 'unclassified' labels where necessary and generates the output. Adds gplas output if `-g` is added.

The `utils.py` script contains some general stuff like checking if a directory exists, and returning codes.
