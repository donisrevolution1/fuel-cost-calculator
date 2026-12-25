import unittest

from fuel_cost import cheaper_fuel, consumption_km_per_liter, cost_per_km, trip_cost


class FuelCostTests(unittest.TestCase):
    def test_consumption(self):
        self.assertAlmostEqual(consumption_km_per_liter(500, 40), 12.5)

    def test_cost_per_km_and_trip(self):
        self.assertAlmostEqual(cost_per_km(6.0, 12.0), 0.5)
        self.assertAlmostEqual(trip_cost(300, 6.0, 12.0), 150.0)

    def test_cheaper_fuel_uses_vehicle_consumption(self):
        self.assertEqual(cheaper_fuel(4.0, 6.0, 8.0, 12.0), "equal")
        self.assertEqual(cheaper_fuel(3.9, 6.0, 8.0, 12.0), "ethanol")
        self.assertEqual(cheaper_fuel(4.2, 6.0, 8.0, 12.0), "gasoline")

    def test_rejects_zero_or_negative_values(self):
        with self.assertRaises(ValueError):
            consumption_km_per_liter(100, 0)
        with self.assertRaises(ValueError):
            trip_cost(-10, 6.0, 12.0)


if __name__ == "__main__":
    unittest.main()
