import pytest

from drone_planner import drone
from drone_planner.data import load
from drone_planner.destinations import load_to_dict
from drone_planner.drone import Drone
from drone_planner.energy import calculate_distance
from drone_planner.route import euclidean_distance, path_builder, quicksort_by_distance


def test_energy_and_range():
    distance, takeoff, landing = calculate_distance(12, 5, 1.225, 1_000_000, 25, 25, 4, 4)
    assert takeoff == pytest.approx(5162.27, abs=0.01)
    assert landing == pytest.approx(4362.24, abs=0.01)
    assert distance == pytest.approx(16674.79, abs=0.01)


def test_messy_destinations_are_cleaned():
    result = load_to_dict(load("messy_destinations"))
    assert result["High_Rise_Building0"] == [-26.311, 30.691, 13.0, "Loading"]
    assert "Repair_Center3" not in result  # altitude too high
    assert "Store18" not in result  # misspelt port type
    assert "Factory25" not in result  # broken number
    assert result["Office2"][0] == -22.411  # the first of two duplicates is kept


def test_sort():
    assert quicksort_by_distance([["c", 3], ["a", 1], ["b", 2]]) == [["a", 1], ["b", 2], ["c", 3]]


def test_route_reaches_destination_within_range():
    origin = ["Farm_Zone3_6", 41.476, 3.028, 67, "Loading"]
    destination = ["Destination", 41.43, 3.62, 34, "Unloading"]
    path = [node for node, _ in path_builder(load("route_nodes"), origin, destination, 15000)]
    assert len(path) == 8
    assert path[0] == origin and path[-1] == destination
    assert all(euclidean_distance(a, b) <= 15000 for a, b in zip(path, path[1:]))


def test_drone_range():
    assert Drone("Test", 5, 1_500_000).calculate_max_range(1_500_000, 12) == pytest.approx(
        25252.70, abs=0.01
    )


def test_bigger_battery_needs_fewer_recharges(capsys):
    drone.run()
    normal, double = capsys.readouterr().out.split("--- Double Battery Scenario ---")
    assert normal.count("Recharge required") == 4
    assert double.count("Recharge required") == 1
