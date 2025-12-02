"""
December 2025, Secret Santa Program
Church of Pentecost - Ostrava Assembly
"""

from typing import List, Dict, Tuple
import random

# Names of church members
member_names: List[str] = [
    "John Wesley",
    "Abigail Books",
    "Michael Lingard",
    "Ruth Woods",
    "Corey Green",
    "Jenny Howards",
]

# Shuffle the names
random.shuffle(member_names)

# Create member_names dictionary
member_names_dict: Dict[int, str] = {
    index + 1: name for index, name in enumerate(member_names)
}

# List containing tuples representing a pair (left person in pair gifts to right person)
pairings: List[Tuple[str, str]] = list()

for gifter_index in member_names_dict:
    giftee = None
    while True:
        giftee = random.choice(member_names)
        if giftee == member_names_dict[gifter_index]:
            continue
        else:
            break
    if len(member_names) == 2 and member_names_dict[gifter_index + 1] in member_names:
        pairings.append(
            (member_names_dict[gifter_index], member_names_dict[gifter_index + 1])
        )
        member_names.remove(member_names_dict[gifter_index + 1])
        continue
    pairings.append((member_names_dict[gifter_index], giftee))
    member_names.remove(giftee)