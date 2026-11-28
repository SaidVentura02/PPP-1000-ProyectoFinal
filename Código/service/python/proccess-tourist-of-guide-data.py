#
#    @author jose.inestroza@unah.edu.hn, iadiazr@unah.hn
#    @version 0.1.0
#    @date 2026/11/24
#

import sys

keys = ["name", "dni", "guide"]

read_data = lambda: str(sys.stdin.read()).strip().split("\n")
process_item = lambda text: str(text).strip().split(",")
process_data = lambda items, keys: [
    {
        f"{keys[key]}":f"{process_item(item)[key]}" for key in range(len(keys))
    } 
    for item in items
]

times = lambda elements, element: len([e for e in elements if e == element])
unique = lambda elements: [
    elements[i] for i in range(len(elements)) if times([elements[j] for j in range(i)], elements[i]) == 0
]

guides = lambda tourists: unique([tourist["guide"] for tourist in tourists])
tourists_by_guide = lambda tourists: [
    tourist for guide in guides(tourists) for tourist in tourists if tourist["guide"] == guide
]

print(
    tourists_by_guide(
        process_data(
            read_data(),
            keys
        )
    )
)
