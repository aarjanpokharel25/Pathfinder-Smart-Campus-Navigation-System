"Dijkstra shortest-path search."

from heapq import heappop, heappush
from math import inf
from time import perf_counter

from core.path import RoutingProfile, SearchResult


def dijkstra(graph, start, goal, profile=RoutingProfile()):
    return _search(graph, start, goal, profile, lambda _: 0)


def _search(graph, start, goal, profile, heuristic):
    if start not in graph.locations or goal not in graph.locations:
        raise ValueError("Start and destination must be on the map.")

    began = perf_counter()
    queue = [(heuristic(start), 0, start)]
    best = {start: 0}
    predecessor = {}
    visited = []

    while queue:
        _, cost, node = heappop(queue)
        if cost != best[node]:
            continue
        visited.append(node)
        if node == goal:
            route = []
            while node != start:
                path = predecessor[node]
                route.append(path)
                node = path.start
            return SearchResult(tuple(reversed(route)), cost, tuple(visited),
                                (perf_counter() - began) * 1000)

        for path in graph.neighbors(node, profile):
            candidate = cost + path.cost(profile)
            if candidate < best.get(path.end, inf):
                best[path.end] = candidate
                predecessor[path.end] = path
                heappush(queue, (candidate + heuristic(path.end), candidate, path.end))

    return SearchResult(None, None, tuple(visited), (perf_counter() - began) * 1000)


def find_path(graph, start, goal, profile=RoutingProfile()):
    """Return (location IDs, distance in metres, explored count, seconds)."""
    return dijkstra(graph, start, goal, profile).as_tuple(start)

