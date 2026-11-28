#
#    @author jose.inestroza@unah.edu.hn, iadiazr@unah.hn
#    @version 0.1.2
#    @date 2026/11/26
#
import sys

keys = ["name", "dni", "destination"]

read_data = lambda: str(sys.stdin.read()).strip().split("\n")
process_item = lambda text: str(text).strip().split(",")
process_data = lambda items, keys: [
    {
        f"{keys[key]}":f"{process_item(item)[key]}" for key in range(len(keys))
    } 
    for item in items if item.strip()
]

times = lambda elements, element: len([e for e in elements if e == element])
unique = lambda elements: [
    elements[i] for i in range(len(elements)) if times([elements[j] for j in range(i)], elements[i]) == 0
]

tourists = lambda visits: unique([{"name": visit["name"], "dni": visit["dni"]} for visit in visits])
destinations_of_tourist = lambda visits, dni: unique([visit["destination"] for visit in visits if visit["dni"] == dni])

tourists_destinations = lambda visits: [
    {"name": tourist["name"], "dni": tourist["dni"], "destination": destination}
    for tourist in tourists(visits)
    for destination in destinations_of_tourist(visits, tourist["dni"])
]

print(
    tourists_destinations(
        process_data(
            read_data(),
            keys
        )
    )
)
