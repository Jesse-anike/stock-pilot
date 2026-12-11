# STOCK PILOT — Inventory Forecast & Reorder Planner

StockPilot helps small retailers turn historical daily sales into simple demand forecasts and reorder suggestions. It uses a transparent moving-average baseline, lead-time demand, and safety stock rather than pretending to know the future.

## Features
- Forecast average daily demand per SKU.
- Estimate demand during supplier lead time.
- Recommend reorder quantities to reach a target coverage window.
- Flag stockout risk and show assumptions.

## CSV format
`date,sku,quantity_sold,current_stock,lead_time_days,target_cover_days`

## Run
```bash
python -m unittest discover -s tests -v
python main.py plan samples/sales.csv
python main.py plan samples/sales.csv --ai
```
Python 3.10+, standard library only. Forecast is a transparent moving-average baseline; optional AI mode explains recommendations, it does not train a demand model. Adjust for seasonality, promotions, and supplier constraints.

Author: Anike-Moses Melie Jesse. MIT License.
