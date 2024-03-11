set -e
# Testing the plasmidCC installation
echo "Installing"
pip install .

echo "Testing"

plasmidCC -h

echo "Testing python script"
plasmidCC -i test/test_ecoli.gfa -o test/ -s 'Escherichia coli' -D -k -f -g


python plasmidCC/plasmid_CC.py -h
