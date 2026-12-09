import json

with open('pdb_custom_report_raw.json', 'r') as raw_file:
    raw_file_list = json.load(raw_file)
    result_chains = open('protein_file_chains.txt', 'w')
    result = open('protein_file.fasta', 'w')
    result_chains_only = open('protein_file_chains_only.txt', 'w')
    count = 0

for protein in raw_file_list:
    entry_ID = protein["identifier"]
    entity = protein["data"]["polymer_entities"]
    sequence = entity[0]["entity_poly"]["pdbx_seq_one_letter_code_can"]
    chain = entity[0]["polymer_entity_instances"][0]["rcsb_polymer_entity_instance_container_identifiers"]["auth_asym_id"]
    
    if entry_ID != "":
        if len(sequence) in range(40, 71):
            result_chains.write(f">{entry_ID}\n{chain}\n{sequence}\n")
            result.write(f">{entry_ID}\n{sequence}\n")
            result_chains_only.write(f">{entry_ID}\n{chain}\n")
            count += 1

print(f"Saved proteins: {count}")
raw_file.close()
result_chains.close()
result.close()
result_chains_only.close()
        