"A* shortest-path search with a Euclidean distance heuristic."


from algorithms.dijkstra import _search
from core.location import straight_line_m
from core.path import RoutingProfile


def astar(graph, start, goal, profile=RoutingProfile()):
    if goal not in graph.locations:
        raise ValueError("Start and destination must be on the map.")
    target = graph.locations[goal]

    def heuristic(node_id):
        node = graph.locations[node_id]
        rise = target.elevation_m - node.elevation_m
        # Any route must cover the direct distance and at least the net elevation change.
        return (straight_line_m(node, target) + profile.uphill_penalty * max(0, rise)
                + profile.downhill_penalty * max(0, -rise))

    return _search(graph, start, goal, profile, heuristic)


def find_path(graph, start, goal, profile=RoutingProfile()):
    """Return (location IDs, distance in metres, explored count, seconds)."""
    return astar(graph, start, goal, profile).as_tuple(start)
