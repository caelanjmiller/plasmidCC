set -e
# Testing the plasmidCC installation
echo "Installing"
pip install .

echo "Testing"

plasmidCC -h

echo "Testing python script"
#plasmidCC -i test/test_ecoli.gfa -s 'Escherichia coli' -D -p plasmidCC/databases/ -g -o test/


python plasmidCC/plasmid_CC.py -h
