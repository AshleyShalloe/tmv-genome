from Bio import SeqIO
import json

infile = open("sequence.gb", "r")
record = list(SeqIO.parse(infile, "gb"))[0]
infile.close()

out_dict = {}

for r in record.features:
    if r.type == "CDS":
        # locus_tag = " ".join(r.qualifiers["locus_tag"])
        note = " ".join(r.qualifiers.get("note", [""]))
        product = " ".join(r.qualifiers["product"])
        location_start = r.location.start
        location_end = r.location.end
        gene = " ".join(r.qualifiers.get("gene", [""]))
        strand = r.location.strand
        print(product, gene)
        # print(
        #     locus_tag,
        #     location_start,
        #     location_end,
        #     strand,
        #     note,
        #     product
        # )
        out_dict[gene] = {
            "start": location_start,
            "stop": location_end,
            "strand": strand,
            "note": f'[{"/".join([product, gene, note])}]',
        }
        
with open("../res/tmv_def.js", "w") as outjs:
    outjs.write("// Attempt at mangling https://www.ncbi.nlm.nih.gov/nuccore/OR082758.1 into JSON\n")
    outjs.write("// Quite possibly Not Correct\n\n")
    outjs.write("var tmv_def = ")
    outjs.write(json.dumps(out_dict, indent=2))