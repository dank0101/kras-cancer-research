
"""
Extract mutations from selected cancer-related genes
from the DepMap OmicsSomaticMutations dataset.

Input:
    OmicsSomaticMutations.csv

Output:
    KRAS_relevant_mutations.csv

This script filters mutation records for KRAS and
11 additional cancer-related genes.
"""

import csv
import os

INPUT = "OmicsSomaticMutations.csv"
OUTPUT = "KRAS_relevant_mutations.csv"

GENES = {
    "KRAS", "STK11", "KEAP1", "TP53",
    "BRAF", "EGFR", "PIK3CA", "NF1",
    "APC", "SMAD4", "RB1", "CDKN2A",
}

GENE_COLUMNS = [
    "HugoSymbol",
    "Hugo_Symbol",
    "Gene",
    "gene",
    "GeneSymbol",
]

print("Reading:", os.path.abspath(INPUT))
print("Output:", os.path.abspath(OUTPUT))

with open(INPUT, "r", encoding="utf-8-sig", newline="") as infile:

    reader = csv.DictReader(infile)

    if not reader.fieldnames:
        raise RuntimeError("The input CSV has no column headers.")

    print("Detected columns:", reader.fieldnames)

    gene_column = next(
        (col for col in GENE_COLUMNS if col in reader.fieldnames),
        None
    )

    if gene_column is None:
        raise RuntimeError(
            "Could not identify the gene symbol column."
        )

    print("Gene column selected:", gene_column)

    count = 0

    with open(OUTPUT, "w", encoding="utf-8", newline="") as outfile:

        writer = csv.DictWriter(
            outfile,
            fieldnames=reader.fieldnames
        )

        writer.writeheader()

        for row in reader:
            gene = row.get(gene_column, "").strip()

            if gene in GENES:
                writer.writerow(row)
                count += 1

                if count % 1000 == 0:
                    print(f"{count:,} mutations extracted...")

print("\n===================================")
print("COMPLETED")
print("===================================")
print(f"Records retained: {count:,}")
print(f"Output file: {OUTPUT}")
