"""Small, dependency-free fuel cost calculations.

The functions in this module help drivers answer three practical questions:
how much fuel a vehicle uses, how much each kilometre costs, and whether
ethanol or gasoline is cheaper for a particular vehicle.
"""

from __future__ import annotations

import argparse


def _positive(name: str, value: float) -> float:
    if value <= 0:
        raise ValueError(f"{name} must be greater than zero")
    return value


def consumption_km_per_liter(distance_km: float, liters_used: float) -> float:
    """Return fuel consumption in kilometres per litre."""
    return _positive("distance_km", distance_km) / _positive(
        "liters_used", liters_used
    )


def cost_per_km(price_per_liter: float, km_per_liter: float) -> float:
    """Return the fuel cost for one kilometre."""
    return _positive("price_per_liter", price_per_liter) / _positive(
        "km_per_liter", km_per_liter
    )


def trip_cost(distance_km: float, price_per_liter: float, km_per_liter: float) -> float:
    """Return the estimated fuel cost of a trip."""
    return _positive("distance_km", distance_km) * cost_per_km(
        price_per_liter, km_per_liter
    )


def cheaper_fuel(
    ethanol_price: float,
    gasoline_price: float,
    ethanol_km_per_liter: float,
    gasoline_km_per_liter: float,
) -> str:
    """Return ``"ethanol"``, ``"gasoline"`` or ``"equal"`` by cost per km."""
    ethanol_cost = cost_per_km(ethanol_price, ethanol_km_per_liter)
    gasoline_cost = cost_per_km(gasoline_price, gasoline_km_per_liter)
    if abs(ethanol_cost - gasoline_cost) < 1e-12:
        return "equal"
    return "ethanol" if ethanol_cost < gasoline_cost else "gasoline"


def main() -> None:
    parser = argparse.ArgumentParser(description="Calculate fuel consumption and trip cost.")
    parser.add_argument("--distance-km", type=float, required=True)
    parser.add_argument("--liters", type=float, required=True, help="Litres used over that distance")
    parser.add_argument("--price-per-liter", type=float, required=True)
    args = parser.parse_args()

    consumption = consumption_km_per_liter(args.distance_km, args.liters)
    print(f"Consumption: {consumption:.2f} km/L")
    print(f"Cost per km: {cost_per_km(args.price_per_liter, consumption):.4f}")
    print(
        "Trip fuel cost: "
        f"{trip_cost(args.distance_km, args.price_per_liter, consumption):.2f}"
    )


if __name__ == "__main__":
    main()
