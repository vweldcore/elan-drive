import argparse

p = argparse.ArgumentParser(description="Elan Drive trip cost and price")
p.add_argument("--km", type=float, required=True, help="loaded km")
p.add_argument("--deadhead", type=float, default=0, help="empty return km")
p.add_argument("--hours", type=float, required=True, help="total trip hours")
p.add_argument("--fuel", type=float, default=1300, help="N per litre")
p.add_argument("--kmpl", type=float, default=7, help="km per litre")
p.add_argument("--wear", type=float, default=60, help="N per km tyres/oil/repairs")
p.add_argument("--hourly", type=float, default=5000, help="your time, N per hour")
p.add_argument("--margin", type=float, default=1.5, help="price = cost x margin")
a = p.parse_args()

if min(a.km, a.hours, a.fuel, a.kmpl) <= 0 or a.deadhead < 0 or a.margin < 1:
    raise SystemExit("Invalid input: values must be positive, margin >= 1")

total_km = a.km + a.deadhead
fuel = total_km / a.kmpl * a.fuel
wear = total_km * a.wear
time = a.hours * a.hourly
floor = fuel + wear + time
price = round(floor * a.margin / 500) * 500

print(f"Fuel   N{fuel:,.0f}")
print(f"Wear   N{wear:,.0f}")
print(f"Time   N{time:,.0f}")
print(f"Floor  N{floor:,.0f}  (never go below this)")
print(f"PRICE  N{price:,.0f}")
