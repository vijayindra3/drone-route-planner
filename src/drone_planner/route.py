"""Build a route from node to node, always staying within the drone's range."""

from drone_planner.data import load

LAT_TO_M = 111132
LON_TO_M = 111412


def convert_to_metres(point):
    lat_m = float(point[1]) * LAT_TO_M
    lon_m = float(point[2]) * LON_TO_M
    return lat_m, lon_m


def euclidean_distance(p1, p2):
    x1, y1 = convert_to_metres(p1)
    x2, y2 = convert_to_metres(p2)
    return ((x2 - x1)**2 + (y2 - y1)**2)**0.5


def quicksort_by_distance(nodes):
    if len(nodes) <= 1:
        return nodes

    pivot = nodes[len(nodes) // 2]

    left = [x for x in nodes if x[1] < pivot[1]]
    middle = [x for x in nodes if x[1] == pivot[1]]
    right = [x for x in nodes if x[1] > pivot[1]]

    return quicksort_by_distance(left) + middle + quicksort_by_distance(right)


def path_builder(data_list, origin_node, dest_node, d_range):
    path = []
    current_origin = origin_node
    path.append((current_origin, None))

    visited_names = [origin_node[0]]

    while True:


        if euclidean_distance(current_origin, dest_node) <= d_range:
            path.append((dest_node, 0))
            break

        distances = []

        for node in data_list:
            if node[0] not in visited_names:
                dist_to_goal = euclidean_distance(node, dest_node)
                distances.append([node, dist_to_goal])

        sorted_neighbors = quicksort_by_distance(distances)

        found_next_step = False

        for k, (node, dist_to_goal) in enumerate(sorted_neighbors):

            dist_from_current = euclidean_distance(current_origin, node)

            if dist_from_current <= d_range:
                current_origin = node
                path.append((node, k))
                visited_names.append(node[0])
                found_next_step = True
                break

        if not found_next_step:
            break

    return path


def main():
    origin = ["Farm_Zone3_6", 41.476, 3.028, 67, "Loading"]
    destination = ["Destination", 41.43, 3.62, 34, "Unloading"]
    drone_range = 15000  # metres

    print("\n--- Generated Path ---\n")
    for step in path_builder(load("route_nodes"), origin, destination, drone_range):
        print(step)


if __name__ == "__main__":
    main()
