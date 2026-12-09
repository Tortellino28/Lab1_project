import random

def read_lines(filename):
    with open(filename) as file:
        return file.readlines()


def write_lines(filename, lines):
    with open(filename, "w") as file:
        file.writelines(lines)


def split_in_half(lines):
    """Mescola le righe e le divide in due metà."""
    shuffled = lines.copy()
    random.shuffle(shuffled)
    half = len(shuffled) // 2
    return shuffled[:half], shuffled[half:]


random.seed(42)

pos_1, pos_2 = split_in_half(read_lines("pos.class"))
neg_1, neg_2 = split_in_half(read_lines("neg.class"))

set_1 = pos_1 + neg_1
set_2 = pos_2 + neg_2

write_lines("set_1.class", set_1)
write_lines("set_2.class", set_2)

# Controlli
for name, data, pos, neg in [("set_1", set_1, pos_1, neg_1),
                             ("set_2", set_2, pos_2, neg_2)]:
    print(f"{name}: {len(data)} righe, {len(pos)} positivi, {len(neg)} negativi")

ids_1 = {line.split()[0] for line in set_1}
ids_2 = {line.split()[0] for line in set_2}
print(f"Accession in comune: {len(ids_1 & ids_2)}")
print(f"Accession unici totali: {len(ids_1 | ids_2)}")