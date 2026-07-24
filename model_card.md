# retail-inventory-safety-stock
Safety stock = z * sigma(recent daily demand) * sqrt(lead time).

- inputs: sku_id, units_forecast_sku_day, lead_time_days, service_level_z
- outputs: safety_stock_units
