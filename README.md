# DataX Labs Internship — Task 2: Data Visualization and Storytelling

## Author
Santosh Bhagwan Shinde

## Objective
Analyze the Kaggle **Sample - Superstore** US sales dataset (`9,994` rows, `2014–2017`) and build a clean, insight-driven visual story highlighting growth trends, profitability drivers, discount risk, regional performance, and actionable recommendations.

## Tools Used
- **Power BI Desktop** (Data modeling, DAX measures, interactive slicers, visual storytelling)
- **Python** (`pandas`, `matplotlib`) — Data audit, EDA verification, and 8 high-resolution charts (`generate_charts.py`)
- **WeasyPrint** — Storyboard PDF report generation (`Superstore_Task2_Visual_Report.pdf`)
- **Git & GitHub**

## Key Metrics Summary (2014–2017 Baseline: 9,994 Rows)
| Metric | Value |
| :--- | :--- |
| Total Sales | `$2,297,200.86` (`+51.4%` from 2014 to 2017; `14.8%` CAGR) |
| Total Profit | `$286,397.02` (`+88.6%` from 2014 to 2017; `23.6%` CAGR) |
| Overall Profit Margin | `12.47%` |
| Unique Orders / Customers | `5,009` orders / `793` customers (`$458.61` AOV) |
| Loss-Making Order Lines | `1,871` (`18.72%`, totaling `-$156,131.29`) |
| Q4 Sales Share (Oct–Dec) | `38.22%` (`$878,077.56`; Nov peak is `5.90x` Feb) |
| Avg. Shipping Lead Time | `3.96` days |

## Key Business Insights
1. **Technology drives profit:** Technology (`36.4%` of sales) generates `50.8%` of total profit (`$145.5K`, `17.4%` margin). `Copiers` (`+$55.6K`, `37.2%` margin), `Paper` (`+$34.1K`, `43.4%` margin), `Art`, `Envelopes`, and `Labels` had zero loss-making lines.
2. **Furniture lags sharply:** Only `2.5%` overall margin (`$18.5K` profit on `$742.0K` sales), pulled down by `Tables` (`-$17.7K`) and `Bookcases` (`-$3.5K`); `Supplies` (`-$1.2K`) is the third loss-making sub-category.
3. **The 20% discount cliff:** Orders with `0%` discount (`4,798` lines) had zero losses (`+$321.0K` profit). Lines discounted above `20%` (`1,393` lines, `15.8%` of sales) lost money `96.8%` of the time (`-$135.4K` net loss); orders at `45%–80%` (`933` lines) lost money `100.0%` of the time.
4. **Discounting explains state losses:** The `10` loss-making states (led by Texas `-$25.7K`, Ohio `-$17.0K`, Pennsylvania `-$15.6K`, Illinois `-$12.6K`) average a `33.6%` row-weighted discount vs. `4.2%` across the `39` profitable states. California, New York, and Washington deliver `64.2%` of total profit.

## Recommendations
1. **Pilot an approval cap on discounts >20%** in high-loss states (TX, OH, PA, IL) and monitor order volume alongside margin recovery.
2. **Re-price loss-prone product lines** (`Tables`, `Bookcases`, and thin-margin electric letter openers inside `Supplies`) and shift promotions toward `Chairs` and `Furnishings`.
3. **Scale high-margin winners & prepare for Q4:** Protect zero-discount discipline in VA, IN, GA, KY, and MN, bundle `Accessories`/`Paper` with `Copiers`, and lock inventory before September ahead of the `38.2%` Q4 spike.

## Data Quality Audit
- **Encoding:** `windows-1252` (contains `225` non-breaking spaces `\xa0` and `16` untrimmed strings in `Product Name`; cleaned for analysis).
- **Postal Codes:** `449` US postal codes are under `10000` and lose leading zeros if imported as numeric — set to **Text** in Power BI.
- **Duplicate Check:** `0` nulls and `0` exact full-row duplicates; `1` content duplicate excluding `Row ID` (`US-2014-150119`, Row IDs `3406` & `3407`, `-$12.06` profit). Baseline reports all `9,994` rows to match default Power BI/Kaggle totals (`9,993` deduplicated rows: `$2,296,919.49` sales, `$286,409.08` profit).

## Power BI DAX Measures
```dax
Total Sales = SUM('Sample - Superstore'[Sales])
Total Profit = SUM('Sample - Superstore'[Profit])
Profit Margin % = DIVIDE([Total Profit], [Total Sales], 0)
Total Orders = DISTINCTCOUNT('Sample - Superstore'[Order ID])
Avg Order Value = DIVIDE([Total Sales], [Total Orders], 0)
Loss Line % = DIVIDE(CALCULATE(COUNTROWS('Sample - Superstore'), 'Sample - Superstore'[Profit] < 0), COUNTROWS('Sample - Superstore'), 0)
```

## Project Structure
- `dataset/Sample - Superstore.csv` — Source Kaggle dataset
- `report/Superstore_Task2_Visual_Report.pdf` — Exported 4-page visual report PDF (`16:9` storyboard)
- `screenshots/01_executive_overview.png` — Page 1: Executive Overview
- `screenshots/02_category_deep_dive.png` — Page 2: Product Profitability
- `screenshots/03_regional_discount.png` — Page 3: Pricing & Geography
- `screenshots/04_summary_storyboard.png` — Page 4: Summary Storyboard & Actions
- `generate_charts.py` — Reproducible Python script generating all 8 clean charts
- `README.md` — Summary of metrics, insights, recommendations, and DAX measures

## How to Run Chart Script
```bash
python generate_charts.py
```
