"""Energy use and maximum range of a drone flight."""

coefficients = {
    "takeoff": {"b1": 80.4, "b0": 13.8},
    "landing": {"b1": 71.5, "b0": -24.3},
    "cruise": {"b1": 68.9, "b0": 16.8}
}


def calculate_energy(m, p, h, V, phase):
    b1 = coefficients[phase]["b1"]
    b0 = coefficients[phase]["b0"]

    energy = (b1 * (m ** 1.5) / (p ** 0.5) + b0) * (h / V)
    return energy


def calculate_distance(Vcr, m, p, Emax, h_takeoff, h_landing, V_takeoff, V_landing):

    E_takeoff = calculate_energy(m, p, h_takeoff, V_takeoff, "takeoff")
    E_landing = calculate_energy(m, p, h_landing, V_landing, "landing")

    b1 = coefficients["cruise"]["b1"]
    b0 = coefficients["cruise"]["b0"]

    denominator = (b1 * (m ** 1.5) / (p ** 0.5)) + b0

    distance = ((Emax - (E_takeoff + E_landing)) * Vcr) / denominator

    return distance, E_takeoff, E_landing


def main():


    flights = [
        {
            "Vcr": 12, "m": 5, "p": 1.2250, "Emax": 1000000,
            "h_takeoff": 25, "h_landing": 25,
            "V_takeoff": 4, "V_landing": 4
        },
        {
            "Vcr": 20, "m": 2, "p": 1.5350, "Emax": 1000000,
            "h_takeoff": 100, "h_landing": 100,
            "V_takeoff": 2, "V_landing": 2
        },
        {
            "Vcr": 4, "m": 10, "p": 1.0250, "Emax": 1000000,
            "h_takeoff": 50, "h_landing": 100,
            "V_takeoff": 3, "V_landing": 1
        }
    ]

    print("=== Predefined Flights ===")

    for i, flight in enumerate(flights, start=1):

        distance, takeoff_energy, landing_energy = calculate_distance(
            flight["Vcr"],
            flight["m"],
            flight["p"],
            flight["Emax"],
            flight["h_takeoff"],
            flight["h_landing"],
            flight["V_takeoff"],
            flight["V_landing"]
        )

        print(f"\nFlight {i}")
        print(f"Takeoff Energy: {takeoff_energy:.2f} J")
        print(f"Landing Energy: {landing_energy:.2f} J")
        print(f"Maximum Range: {distance:.2f} m")

    #                   Manual Entry
    print("\n--- Calculate Your Own Flight ---")

    try:
        user_vcr = float(input("Enter cruise speed (Vcr): "))
        user_m = float(input("Enter drone mass (m): "))
        user_p = float(input("Enter air density (p): "))
        user_emax = float(input("Enter max energy (Emax): "))
        user_ht = float(input("Enter takeoff height: "))
        user_hl = float(input("Enter landing height: "))
        user_vt = float(input("Enter takeoff speed: "))
        user_vl = float(input("Enter landing speed: "))

        dist, te, le = calculate_distance(
            user_vcr, user_m, user_p, user_emax,
            user_ht, user_hl, user_vt, user_vl
        )

        print("\nUser Flight Results:")
        print(f"Takeoff Energy: {te:.2f} J")
        print(f"Landing Energy: {le:.2f} J")
        print(f"Maximum Distance: {dist:.2f} m")

    except ValueError:
        print("Invalid input. Please enter numbers only.")


if __name__ == "__main__":
    main()
