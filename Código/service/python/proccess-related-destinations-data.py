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
    {f"{keys[key]}":f"{process_item(item)[key]}" for key in range(len(keys))} for item in items
]

times = lambda elements, element: len([e for e in elements if e == element])
unique = lambda elements: [
    elements[i] for i in range(len(elements)) if times([elements[j] for j in range(i)], elements[i]) == 0
]

destinations = lambda visits: unique([visit["destination"] for visit in visits])
dnis_of_destination = lambda visits, destination: [
    visit["dni"] for visit in visits if visit["destination"] == destination
]
other_destinations = lambda visits, destination: unique([
    visit["destination"] for visit in visits
    if visit["destination"] != destination and times(dnis_of_destination(visits, destination), visit["dni"]) > 0
])

related_destinations = lambda visits: [
    {"destination": destination, "related": related}
    for destination in destinations(visits)
    for related in other_destinations(visits, destination)
]

print(
    related_destinations(
        process_data(
            read_data(),
            keys
        )
    )
)
