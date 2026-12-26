# Source - https://stackoverflow.com/a/21205851
# Posted by Rushy Panchal, modified by community. See post 'Timeline' for change history
# Retrieved 2026-12-25, License - CC BY-SA 3.0
# MODIFIED

import random
from random import choice
import tomllib
# Source - https://docs.python.org/3/library/tomllib.html
with open("toml_file.toml", "rb") as f: 
    data = tomllib.load(f)
print(data["length"])

nucleotides = ['A', 'G', 'C', 'T']
length = data["length"]
L0 = ''
for i in range(length):
    base=choice(nucleotides)
    L0+=base
print(f"The ancestor: {L0}")

number_of_gens = data["number_of_gens"]
mutation_probability = data["mutation_probability"]
generations = [{"L0": L0}]
split_generations = data["split_generations"]

# inpiration from Session 10 Complements of nucleotide sequences.ipynb
mutations_dictionary = {
    "A": ["G", "C", "T"],
    "G": ["A", "C", "T"],
    "C": ["A", "G", "T"],
    "T": ["A", "G", "C"],}

def mutate(sequence, mutation_probability):
    """
    Takes a sequence and mutates it based on the given probability
    A mutation is a random change in the sequence, where a base is replaced by another base
    """
    mutated_sequence = []
    for base in sequence:
        if random.random() < mutation_probability:
            mutated_base = random.choice(mutations_dictionary[base])
            mutated_sequence.append(mutated_base)
        else:
            mutated_sequence.append(base)
    return ''.join(mutated_sequence)


for gen in range(1, number_of_gens + 1):
    new_generation_dict = {}

    for name, current in generations[-1].items():
        new_generation_dict[name] = mutate(current, mutation_probability)
        #print(f"{name} {gen}: {new_generation_dict[name]}")

    if gen in split_generations:
        parent_name, parent_sequence = random.choice(list(new_generation_dict.items()))
        new_name = f"L{len(new_generation_dict)}"
        new_generation_dict[new_name] = parent_sequence
        print(f"Generation {gen}: {new_name} splits from {parent_name} with sequence {parent_sequence}")

    generations.append(new_generation_dict)


#fasta file write, inspired by : 
# https://github.com/zaneveld/full_spectrum_bioinformatics/blob/master/content/06_biological_sequences/reading_and_writing_fasta_files.ipynb

for name, current in generations[-1].items():
    print(name,"\t",current)

output_path = 'fasta_file.fasta'
output_file = open(output_path,'w')
for name, current in generations[-1].items():
    identifier_line = ">" + name + "\n"
    output_file.write(identifier_line)
    sequence_line = current + "\n"
    output_file.write(sequence_line)
    
output_file.close()