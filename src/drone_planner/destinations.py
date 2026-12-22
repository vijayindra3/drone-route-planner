"""Load destinations from messy data, keeping only the valid ones."""

from drone_planner.data import load


def is_valid_name(name):
    if not name:
        return False
    return name.replace("_", "").isalnum()


def is_valid_port(port):
    return port in ["Loading", "Unloading"]


def convert_to_float(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def load_to_dict(data):

    destinations = {}

    for row in data:

        if not isinstance(row, list) or len(row) < 5:
            continue

        name = str(row[0]).strip()
        port = str(row[4]).strip()

        lon = convert_to_float(row[1])
        lat = convert_to_float(row[2])
        alt = convert_to_float(row[3])

        if not is_valid_name(name):
            continue
        if lon is None or lat is None or alt is None:
            continue
        if not (-90 <= lon <= 90 and -90 <= lat <= 90):
            continue
        if not (0 <= alt <= 100):
            continue
        if not is_valid_port(port):
            continue

        if name in destinations:
            continue

        destinations[name] = [lon, lat, alt, port]

    return destinations


def main():
    destinations = load_to_dict(load("messy_destinations"))

    print("\n--- Valid Destinations Loaded ---")
    for name, info in destinations.items():
        print(f"{name} : {info}")

    print("\n" + "=" * 35)
    print("--- Add Your Own Destination ---")

    choice = input("Would you like to add a custom destination? (yes/no): ").strip().lower()

    if choice == "yes" or choice == "y":

        name = input("Enter Name Of the Destination: ").strip()
        lon_in = input("Enter Longitude (-90 to 90): ")
        lat_in = input("Enter Latitude (-90 to 90): ")
        alt_in = input("Enter Altitude (0 to 100): ")
        port = input("Enter Port (Loading or Unloading): ").strip()

        lon = convert_to_float(lon_in)
        lat = convert_to_float(lat_in)
        alt = convert_to_float(alt_in)

        valid = True

        if not is_valid_name(name):
            print("Error: Invalid name format.")
            valid = False

        elif lon is None or lat is None or alt is None:
            print("Error: Coordinates and Altitude must be numbers.")
            valid = False

        elif not (-90 <= lon <= 90 and -90 <= lat <= 90):
            print("Error: Longitude/Latitude out of bounds (-90 to 90).")
            valid = False

        elif not (0 <= alt <= 100):
            print("Error: Altitude out of bounds (0 to 100).")
            valid = False

        elif not is_valid_port(port):
            print("Error: Port must be exactly 'Loading' or 'Unloading'.")
            valid = False

        elif name in destinations:
            print("Error: This destination name already exists.")
            valid = False

        if valid:
            destinations[name] = [lon, lat, alt, port]
            print(f"Success! {name} has been added to memory.")
        else:
            print("Destination was NOT added due to errors.")

    else:
        print("No new destination added.")


    print("\n--- Final Destinations ---")
    print(destinations)


if __name__ == "__main__":
    main()
