output = open('mmseqs2_kunitz_clusters_chains_only.out', 'w')
clusters = []
chains = []
with open('mmseqs2_kunitz_clusters.out', 'r') as c:
    for line in c:
        if line.startswith('>') == True:
            clusters.append(line.strip())

with open('protein_file_chains_only.txt', 'r') as p:
    for clust in clusters:
        p.seek(0)
        for line in p:
            if line.startswith(clust) == True:
                chains.append(p.readline().rstrip())

for clust, chain in zip(clusters, chains):
    output.write(f'{clust}\n{chain}\n')

c.close()
p.close()
output.close()