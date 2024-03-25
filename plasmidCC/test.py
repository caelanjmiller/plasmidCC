import plasmidEC
import scripts.extract_nodes
import scripts.run_centrifuge
import scripts.download_centrifuge_db
import scripts.process_centrifuge
print("Loading complete")

print("Testing node extraction")
seqmap = scripts.extract_nodes.extract_nodes("test/test_ecoli.gfa","test/","test_ecoli","gfa",1000)
#scripts.extract_nodes.extract_nodes("test/test_ecoli.fasta","test/","test_ecoli","gfa",1000)
print("Test complete")



#scripts.download_centrifuge_db.download("chromosome_plasmid_db","databases")

scripts.run_centrifuge.run("test/test_ecoli.fasta","test/","databases/chromosome_plasmid_db",2)

cf_w = scripts.process_centrifuge.process("test/","test_ecoli","test/")

scripts.process_centrifuge.extract_gplas(cf_w, seqmap, "test/","test_ecoli")

scripts.process_centrifuge.write_fasta(cf_w,seqmap,"test/","test_ecoli")