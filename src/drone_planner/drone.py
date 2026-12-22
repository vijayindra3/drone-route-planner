"""Simulate a drone that plans a route and finds where it must recharge."""

from drone_planner.data import load


class Drone:

    def __init__(self, name, weight, maximum_energy):

        self.name = name
        self.weight = weight
        self.maximum_energy = maximum_energy
        self.current_energy = maximum_energy
        self.destinations = {}
        self.current_path = []


        self.LAT_TO_M = 111132
        self.LON_TO_M = 111412
        self.p = 1.2250


    def get_energy(self):
        return self.current_energy


    def set_weight(self, new_weight):
        self.weight = new_weight


    def get_distance(self, p1, p2):
        x1 = float(p1[1]) * self.LAT_TO_M
        y1 = float(p1[2]) * self.LON_TO_M
        x2 = float(p2[1]) * self.LAT_TO_M
        y2 = float(p2[2]) * self.LON_TO_M
        return ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5


    def calculate_trip_energy(self, dist, Vcr, h_avg):
        b1, b0 = 68.9, 16.8
        power = (b1 * (self.weight ** 1.5 / (self.p ** 0.5)) + b0)
        time = dist / Vcr
        return power * time

    def calculate_max_range(self, energy_available, Vcr):
        b1, b0 = 68.9, 16.8
        denominator = (b1 * (self.weight ** 1.5 / (self.p ** 0.5))) + b0
        return (energy_available * Vcr) / denominator


    def load_destinations(self, data_array):

        for item in data_array:
            try:
                name = item[0]
                lon = float(item[1])
                lat = float(item[2])
                alt = float(item[3])
                port = item[4]

                if name.replace("_", "").isalnum() and \
                        -90 <= lon <= 90 and -90 <= lat <= 90 and \
                        0 <= alt <= 100 and \
                        port in ["Loading", "Unloading"]:

                    if name not in self.destinations:
                        self.destinations[name] = [lon, lat, alt, port]

            except (TypeError, ValueError, IndexError, AttributeError):
                continue


    def generate_path(self, origin, destination, drone_range):

        path = [(origin, None)]
        curr = origin
        visited = [origin[0]]

        while True:


            if self.get_distance(curr, destination) <= drone_range:
                path.append((destination, 0))
                break

            neighbors = []

            for name, info in self.destinations.items():
                if name not in visited:
                    node = [name] + info
                    neighbors.append((node, self.get_distance(node, destination)))


            for i in range(len(neighbors)):
                for j in range(len(neighbors) - i - 1):
                    if neighbors[j][1] > neighbors[j + 1][1]:
                        neighbors[j], neighbors[j + 1] = neighbors[j + 1], neighbors[j]

            found = False

            for k, (node, _) in enumerate(neighbors):
                if self.get_distance(curr, node) <= drone_range:
                    curr = node
                    path.append((node, k))
                    visited.append(node[0])
                    found = True
                    break

            if not found:
                break

        self.current_path = path
        return path


    def check_recharges(self):

        print(f"\nRecharge Check for {self.name}")
        energy = self.maximum_energy

        for i in range(len(self.current_path) - 1):

            p1 = self.current_path[i][0]
            p2 = self.current_path[i + 1][0]


            dist = self.get_distance(p1, p2)


            h_avg = (float(p1[3]) + float(p2[3])) / 2

            cost = self.calculate_trip_energy(dist, 12, h_avg)

            if cost > energy:
                print(f"Recharge required at {p1[0]}")
                energy = self.maximum_energy

            energy -= cost

        print("Recharge analysis complete.\n")


def run():
    data = load("drone_destinations")

    print("\n--- Drone Simulation Started ---")

    drone = Drone("UEA_Explorer", 5, 1500000)

    drone.load_destinations(data)

    max_range = drone.calculate_max_range(1500000, 12)
    print(f"Calculated Range: {max_range:.2f} metres")


    origin = ['Depot_Zone3_498', 41.787, 3.328, 84, 'Loading']
    destination = ['Destination', 41.245, 3.963, 23, 'Unloading']

    print("\n--- Generating Path 1 ---")
    drone.generate_path(origin, destination, max_range)
    drone.check_recharges()


    print("\n--- Double Battery Scenario ---")

    big_drone = Drone("Power_Drone", 5, 3000000)
    big_drone.load_destinations(data)

    big_range = big_drone.calculate_max_range(3000000, 12)
    big_drone.generate_path(origin, destination, big_range)
    big_drone.check_recharges()


if __name__ == "__main__":
    run()
