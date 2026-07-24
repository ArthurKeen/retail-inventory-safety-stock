"""retail-inventory-safety-stock — safety stock from demand variability and lead time.

Classic z * sigma * sqrt(lead time). Consumes units_forecast_sku_day.
Emits safety_stock_units.
"""
INPUTS = ["sku_id", "units_forecast_sku_day", "lead_time_days", "service_level_z"]
OUTPUT = "safety_stock_units"

SAMPLE = [
    {"sku_id": "K1", "units_forecast_sku_day": 41.0, "lead_time_days": 7, "service_level_z": 1.65,
     "recent_daily": [30, 28, 34, 52, 41, 58, 49]},
    {"sku_id": "K2", "units_forecast_sku_day": 18.0, "lead_time_days": 14, "service_level_z": 2.05,
     "recent_daily": [16, 21, 14, 19, 22, 17, 15]},
]


def sigma(series):
    """Sample standard deviation of recent daily demand."""
    n = len(series)
    mean = sum(series) / n
    return (sum((x - mean) ** 2 for x in series) / (n - 1)) ** 0.5


def predict(row):
    return row["service_level_z"] * sigma(row["recent_daily"]) * (row["lead_time_days"] ** 0.5)


def main():
    print("model: retail-inventory-safety-stock")
    print(f"  emits {OUTPUT} from {INPUTS}")
    for r in SAMPLE:
        print(f"    sku_id={r['sku_id']} sigma={sigma(r['recent_daily']):.2f} "
              f"lead_time_days={r['lead_time_days']} z={r['service_level_z']} -> {OUTPUT}={predict(r):.1f}")


if __name__ == "__main__":
    main()
