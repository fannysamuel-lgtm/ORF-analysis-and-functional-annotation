from Bio import SeqIO
from Bio.Blast import NCBIWWW
from Bio.Blast import NCBIXML
print("all successful")

#2. Sequence Quality Analysis

record =SeqIO.read("ORF8Protein.fasta", "fasta")

print("The Sequence ID:", record.id)
print("The Sequence Description:", record.description)
print("Sequence:", record.seq)
print("Type of the seq record:", type(record))

print("The Length of the Amino acid:", len(record))

# Amino acid composition

sequence = str(record.seq)

aa_count = {}

for aa in sequence:
    aa_count[aa] = aa_count.get(aa, 0) + 1

print("Amino acid composition:")
for aa, count in sorted(aa_count.items()):
    print(f"{aa}: {count}")

    #3. Sequence Filtering & Validation

if len(record.seq) < 50:
    print("Too short sequence")
else:
    print("Sequence is fine")

#4. Homology Search (BLAST)


result_handle = NCBIWWW.qblast(
    program="blastp",
    database="nr",
    sequence= record.seq
)

with open("blast_result.xml", "w") as b:
    b.write(result_handle.read())


print("BLAST performed successfully. Results saved to blast_results.xml")

with open("blast_result.xml") as b:
    blast_record = NCBIXML.read(b)

top_hit = blast_record.alignments[0]
top_hsp = top_hit.hsps[0]

#closest homolog

print("Closest homolog:")
print("Protein:", top_hit.hit_def)
print("Length:", top_hit.length)
print("E-value:", top_hsp.expect)
print("Identity:", top_hsp.identities, "/", top_hsp.align_length)
print("Percent identity:", (top_hsp.identities / top_hsp.align_length) * 100)

#Identify Conserved Regions

print("Query sequence:")
print(top_hsp.query)

print("Match:")
print(top_hsp.match)

print("Subject sequence:")
print(top_hsp.sbjct)

#Step 5: Functional Annotation

from Bio import SeqIO
record = SeqIO.read("ORF8Protein.fasta", "fasta")
print(record.id)
print(record.description)
print(len(record.seq))
print(record.seq)

#Predict: Funtion, Biological role, Organism relevance

#Funtional predication
#ORF8 is predicted to be a secreted immunomodulatory accessory protein with an immunoglobulin-like fold that interacts with host immune and ER stress pathways.

#Biological role
#It contributes to immune evasion (e.g., MHC-I downregulation, interferon suppression) and can promote inflammation via host immune activation.

#Organism relevance
#ORF8 enhances SARS-CoV-2 adaptation to human hosts, influencing viral replication efficiency and disease severity.


#step 6:Biological Interpretation(research outcome)
#what does this sequence likely do?
#This sequence likely encodes a secreted viral accessory protein that modulates the host immune system, helping the virus evade immune detection and influence inflammation during infection.

# Why do scientists think so?
#The sequence matches known SARS-CoV-2 ORF8 proteins and contains regions linked to immune-receptor binding and secretion; ORF8 is known to interact with host immune molecules (e.g., MHC proteins, cytokine receptors).

#What evidence supports this claim?
#Experiments show ORF8 directly binds MHC-I molecules and causes their degradation, reducing antigen presentation and helping infected cells escape T-cell killing.
#Other studies show ORF8 reduces MHC-II expression and can bind cytokine receptors, altering immune signaling and inflammation.