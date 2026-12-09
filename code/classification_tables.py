def read_evalues(tbl_file):
    """Restituisce {nome sequenza: E-value del miglior dominio}."""
    evalues = {}
    with open(tbl_file) as file:
        for line in file:
            if line.startswith("#"):
                continue
            fields = line.split()
            name = fields[0]
            evalues[name] = float(fields[7])  # colonna 8: best 1 domain
    return evalues


def make_table(fasta_file, tbl_file, label, output_file):
    """Scrive: accession, E-value, classe reale."""
    evalues = read_evalues(tbl_file)
    total = 0
    missing = 0

    with open(fasta_file) as fasta, open(output_file, "w") as output:
        for line in fasta:
            if not line.startswith(">"):
                continue
            name = line[1:].split()[0]   # es. sp|P00974|BPT1_BOVIN
            accession = name.split("|")[1]

            if name in evalues:
                evalue = evalues[name]
            else:
                evalue = 100             # valore fittizio: assente dalla tabella
                missing += 1

            output.write(f"{accession}\t{evalue}\t{label}\n")
            total += 1

    print(f"{output_file}: {total} righe, {missing} con E=100 assegnato")
    return total


n_pos = make_table("positives_filtered.fasta", "pos_hits.tbl", 1, "pos.class")
n_neg = make_table("uniprot_kunitz_negatives.fasta", "neg_hits.tbl", 0, "neg.class")
print(f"Totale: {n_pos + n_neg}")