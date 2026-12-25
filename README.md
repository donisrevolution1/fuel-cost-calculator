# Fuel Cost Calculator

A small, dependency-free Python tool for calculating vehicle fuel consumption,
cost per kilometre, trip fuel cost, and whether ethanol or gasoline is cheaper
for a specific vehicle.

## Why

Rules of thumb are useful, but every vehicle behaves differently. This project
uses the vehicle's own consumption on each fuel, so the comparison reflects
real driving instead of a generic percentage.

## Usage

```bash
python3 fuel_cost.py --distance-km 500 --liters 40 --price-per-liter 6.00
```

Example output:

```text
Consumption: 12.50 km/L
Cost per km: 0.4800
Trip fuel cost: 240.00
```

You can also import the functions:

```python
from fuel_cost import cheaper_fuel, consumption_km_per_liter, trip_cost

print(consumption_km_per_liter(500, 40))       # 12.5 km/L
print(trip_cost(300, 6.00, 12.0))              # 150.00
print(cheaper_fuel(3.90, 6.00, 8.0, 12.0))     # ethanol
```

## Tests

```bash
python3 -m unittest -v
```

## Português

Ferramenta simples em Python, sem dependências, para calcular consumo em km/L,
custo por quilômetro, custo de combustível de uma viagem e comparar etanol e
gasolina usando o consumo real do veículo em cada combustível.

## License

MIT. See [LICENSE](LICENSE).
