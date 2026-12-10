"""Transparent 3-month moving-average baseline for synthetic portfolio data."""
import csv
from collections import defaultdict
from pathlib import Path
months=['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
field='Appointments'
values=defaultdict(float)
with (Path(__file__).resolve().parents[1]/"data"/"sample_data.csv").open(encoding="utf-8-sig",newline="") as f:
    for row in csv.DictReader(f): values[row["Month"]]+=float(row[field])
series=[values[m] for m in months]
print("Last 3 periods:",series[-3:])
print("Next-period baseline:",round(sum(series[-3:])/3,2))
print("Baseline only; validate seasonality and business context before decisions.")
