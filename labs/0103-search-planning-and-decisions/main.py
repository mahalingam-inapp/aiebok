"""Lab 1.3: Search, Planning, and Decisions"""

from heapq import heappop, heappush

def shortest(graph, start, goal):
    queue = [(0, (start,))]
    best = {start: 0}
    while queue:
        minutes, path = heappop(queue)
        place = path[-1]
        if minutes != best[place]:
            continue
        if place == goal:
            return minutes, path
        for step, cost in graph.get(place, ()):
            candidate = minutes + cost
            if step not in best or candidate < best[step]:
                best[step] = candidate
                heappush(queue, (candidate, (*path, step)))
    return None

graph = {
    "Entrance": [("Gate", 4), ("Ramp", 3), ("Detour", 5)],
    "Gate": [("Lift", 2)], "Ramp": [("Passage", 4)],
    "Passage": [("Lift", 3)], "Detour": [("Lift", 7)],
}
assert shortest(graph, "Entrance", "Lift") == (6, ("Entrance", "Gate", "Lift"))
closed = {**graph, "Entrance": [edge for edge in graph["Entrance"] if edge[0] != "Gate"]}
result = shortest(closed, "Entrance", "Lift")
assert result == (10, ("Entrance", "Ramp", "Passage", "Lift"))
assert shortest({}, "Entrance", "Lift") is None
print("Gate closed:", result)
