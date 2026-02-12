# ORF-analysis-and-functional-annotation
📌 Project Overview
This project focuses on the computational characterization of the SARS-CoV-2 ORF8 accessory protein using a structured bioinformatics pipeline. The study applies homology-based annotation and sequence analysis to predict the biological role of ORF8.

🔬 Research Question
Given a viral accessory protein sequence (ORF8), how can computational sequence analysis be used to assess its quality, similarity, and predict its biological function?
This question drives the entire pipeline.

🧾 Target Protein Information
Protein Name: ORF8 (Accessory protein 8)
Organism: Severe acute respiratory syndrome coronavirus 2 (SARS-CoV-2)
UniProt Accession: P0DTC8
NCBI RefSeq Protein: YP_009724396.1
Reference Genome: NC_045512.2
Protein Length: 121 amino acids

🛠️ Bioinformatics Pipeline
This project follows a structured continuous pipeline:

1️⃣ Sequence Retrieval
Retrieved ORF8 protein sequence from UniProt and NCBI in FASTA format.

2️⃣ Sequence Quality Analysis
Verified sequence length (121 aa).
Checked for invalid characters and formatting.
Confirmed completeness of sequence.

3️⃣ Sequence Filtering & Validation
Ensured non-redundancy.
Confirmed that the sequence corresponds to the reference SARS-CoV-2 strain.

4️⃣ Homology Search (BLASTp)
Performed BLASTp against NCBI protein database.
Analyzed:
Percentage identity
Query coverage
E-value
Conserved regions
Identified strong similarity with ORF8 proteins from related coronaviruses.

5️⃣ Functional Annotation
Analyzed conserved domains.
Reviewed UniProt functional annotations.
Examined Gene Ontology (GO) terms where available.
Identified structural and functional features.

6️⃣ Biological Interpretation
Integrated BLAST and annotation results.
Interpreted ORF8’s potential role in:
Host immune modulation
Viral pathogenesis
Immune evasion mechanisms

📊 Key Results
ORF8 shows high similarity to SARS-related coronavirus ORF8 proteins.
Conserved regions suggest functional importance.
Homology-based evidence supports a role in host immune interaction.
Computational annotation aligns with literature reports of immune modulation activity.
🧠 Skills & Concepts Applied

Protein sequence analysis
BLAST interpretation
Homology-based functional prediction
Biological data interpretation
Research-oriented pipeline design

📁 Project Structure

Functional_Sequence_Characterization/
│
├── data/
│   └── ORF8_sequence.fasta
│
├── analysis/
│   ├── blast_results.txt
│   ├── annotation_summary.txt
│
├── results/
│   ├── qc_summary.txt
│   └── functional_annotation.txt
│
└── README.md
🔎 Tools Used

UniProt
NCBI BLASTp
NCBI Protein Database
InterPro / Pfam (if applicable)
ExPASy ProtParam (optional physicochemical analysis

📌 Conclusion
Using a structured bioinformatics pipeline, the SARS-CoV-2 ORF8 protein was computationally characterized. Homology-based annotation and similarity analysis indicate that ORF8 likely plays a role in host immune modulation and viral adaptation.
This project demonstrates how computational biology can be used to infer biological meaning from sequence data.
🚀 Future Work

Structural modeling of ORF8
Protein–protein interaction analysis
Mutation impact analysis across SARS-CoV-2 variants
Comparative evolutionary study among coronaviruses
📎 Author

FANNY R

Undergraduate Bioinformatics Project
Focused on applied sequence analysis and functional annotation.
Linkedln:https://www.linkedin.com/in/fanny-samuel-bioinformatics


