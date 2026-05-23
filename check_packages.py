
import importlib.util

packages = [
    "yfinance",
    "pandas",
    "statsmodels",
    "sklearn",
    "matplotlib"
]

missing = []

for package in packages:
    if importlib.util.find_spec(package) is None:
        missing.append(package)

if missing:
    print("MISSING:" + ",".join(missing))
else:
    print("ALL_INSTALLED")
