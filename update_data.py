"""Fetch new data and save it. GitHub runs this by itself every 6 hours."""
import sys
import flood_core as fc
try:
    r = fc.build()
except Exception as ex:
    sys.exit(f"PROBLEM: {ex}")
fc.save(r)
fc.archive(r)
n = {}
for d in r["districts"].values():
    n[fc.LEVEL_NAME[d["level"]]] = n.get(fc.LEVEL_NAME[d["level"]], 0) + 1
print("Forecast saved. Districts:", ", ".join(f"{k} {v}" for k, v in n.items()))
