# Drone Route Planner

A Python project that works out how far a delivery drone can fly, plans a route within that range, and finds where the drone must recharge. It uses only the standard library.

## Features

- **Energy and range:** calculates the energy for takeoff and landing, and the distance left for cruising
- **Data cleaning:** loads destinations from messy data and skips broken numbers, impossible values, misspellings and duplicates
- **Route planning:** moves from node to node towards the destination without going beyond the drone's range
- **Recharge simulation:** compares a normal battery with one twice the size

## Setup

You need Python 3.10 or newer.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
```

## Run it

```bash
python -m drone_planner.energy         # energy and range, with your own values too
python -m drone_planner.destinations   # clean the data and add a destination
python -m drone_planner.route          # plan a route
python -m drone_planner.drone          # simulate the drone and its recharges
```

Output of the simulation:

```text
--- Drone Simulation Started ---
Calculated Range: 25252.70 metres

--- Generating Path 1 ---

Recharge Check for UEA_Explorer
Recharge required at Warehouse_Zone3_33
Recharge required at Factory_Zone3_35
Recharge required at Factory_Zone3_342
Recharge required at Store_Zone3_274
Recharge analysis complete.


--- Double Battery Scenario ---

Recharge Check for Power_Drone
Recharge required at Farm_Zone3_241
Recharge analysis complete.
```

## How the route planner works

1. If the destination is within range, fly straight there.
2. Otherwise, sort the unvisited nodes by their distance to the destination.
3. Fly to the first one in that list that is within range, then repeat.

This greedy method is simple and fast, but it does not always find the shortest route. It can also stop at a dead end, because it never goes back to try another way.

## Project structure

```text
src/drone_planner/
  energy.py         Energy and range formulas
  destinations.py   Data cleaning
  route.py          Route planning
  drone.py          Drone class and recharge simulation
  data.py           Reads the sample data
data/               Sample data
tests/              Automated tests
```

Run the tests with `pytest`.

## Limitations

- Distances use a flat approximation of the Earth, so they are not accurate for real navigation.
- The recharge simulation counts cruising energy only, not takeoff and landing.
- Wind, payload changes and no-fly zones are not included.

## About

Written by Vijayindra H P as Python coursework at the University of East Anglia, 2026. The sample data was provided with the coursework.
