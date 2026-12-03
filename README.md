# AI-Driven Demand Forecasting & Inventory Optimization for Multi-Warehouse Supply Chains

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Random_Forest-green)
![Supply Chain](https://img.shields.io/badge/Supply%20Chain-Analytics-orange)
![Inventory Management](https://img.shields.io/badge/Inventory-Optimization-red)

An end-to-end supply chain analytics and decision-support project that connects machine-learning-based demand forecasting with SKU-level inventory planning, warehouse-wise inventory health monitoring, replenishment alerts, and procurement strategy recommendations.

---

## Interactive Dashboard Preview

![Supply Chain Intelligence Dashboard](images/dashboard_overview.jpg)

---

## Table of Contents

- [Project Overview](#project-overview)
- [Business Problem](#business-problem)
- [Project Scope](#project-scope)
- [Dataset Summary](#dataset-summary)
- [Project Architecture](#project-architecture)
- [Exploratory Data Analysis](#exploratory-data-analysis)
- [Feature Engineering](#feature-engineering)
- [Demand Forecasting](#demand-forecasting)
- [Model Evaluation](#model-evaluation)
- [Inventory Optimization](#inventory-optimization)
  - [ABC Analysis and Pareto Analysis](#abc-analysis)
  - [Safety Stock](#safety-stock-calculation)
  - [Reorder Point](#reorder-point-rop)
  - [Economic Order Quantity](#economic-order-quantity-eoq)
  - [Inventory Control Insights](#inventory-control-insights)
- [Inventory Alerts and Monitoring](#inventory-alerts-and-monitoring)
- [Warehouse-wise Performance](#warehouse-wise-inventory-performance--replenishment-dashboard)
- [Procurement Analytics: Kraljic Matrix](#procurement-analytics)
- [Inventory Policy Recommendation Engine](#inventory-policy-recommendation-engine)
- [Executive Supply Chain KPI Scorecard](#executive-supply-chain-kpi-scorecard)
- [Key Business Insights](#key-business-insights)
- [Analytical Outputs](#final-analytical-outputs)
- [Repository Structure](#repository-structure)
- [Technologies Used](#technologies-used)
- [How to Run](#how-to-run)
- [Assumptions and Interpretation Notes](#assumptions-and-interpretation-notes)
- [Project Outcomes](#project-outcomes)
- [Author](#author)

---

## Project Overview

Modern supply chains face two closely connected challenges:

- **Demand uncertainty** — customer demand changes over time due to seasonality, promotions, holidays, and other factors.
- **Inventory inefficiency** — excess stock ties up working capital, while insufficient stock increases the risk of stockouts and service-level failures.

Poor demand planning can lead to stockouts, excess inventory, high holding costs, and reduced service levels.

This project develops an end-to-end Supply Chain Analytics System that combines:

- Machine-learning-based demand forecasting
- Exploratory data analysis and feature engineering
- ABC inventory classification and Pareto analysis
- Safety stock calculation
- Reorder Point (ROP) determination
- Economic Order Quantity (EOQ) calculation
- Inventory control visualizations and SKU-level alerts
- Warehouse-wise inventory health and replenishment analysis
- Kraljic procurement risk classification
- Inventory policy recommendations
- Executive supply chain KPI benchmarking

The objective is to transform historical demand and inventory inputs into actionable inventory, replenishment, and procurement decisions.

> **Data note:** The project uses structured, generalized/synthetic supply-chain inputs for analytical demonstration. The analysis should not be interpreted as reporting the confidential operational performance of a real company.

## Business Problem

Organizations managing multiple warehouses and thousands of SKUs need to answer four practical questions.

### Demand Planning
- How much demand is expected over the planning horizon?
- Which product, calendar, or promotional features are associated with demand variation?

### Inventory Control
- Which products account for the largest share of inventory consumption value?
- What inventory buffer is required to protect against demand variability?
- Which SKUs are at risk of stockout or excess stock?

### Replenishment
- When should a replenishment order be triggered?
- What quantity should be considered when placing an order?
- Which warehouses have the greatest replenishment burden?

### Procurement
- Which products have high profit impact and/or supply risk?
- Which inventory and supplier-management policies should be prioritized?

The project provides an analytical workflow to support these decisions.

## Project Scope

| Layer | Analysis / Deliverable |
|---|---|
| Demand analytics | Data quality checks, EDA, calendar and lag features (28 engineered predictors) |
| Forecasting | Linear Regression, Ridge Regression, Random Forest, and Tuned XGBoost comparison |
| Inventory classification | ABC classification and Pareto analysis |
| Inventory planning | Safety Stock, ROP, and EOQ |
| Inventory control | EOQ cost trade-off curves and inventory depletion curves |
| SKU monitoring | Critical, Warning, Healthy, and warehouse-level Overstock classification |
| Warehouse monitoring | Warehouse performance summary, status percentages, risk heatmap, replenishment gap |
| SKU prioritization | Top 20 SKUs ranked by ROP |
| Procurement | Kraljic Matrix and strategic-product analysis |
| Decision support | SKU-level inventory policies and recommendations |
| Executive KPIs | End-to-end Supply Chain KPI Scorecard (Forecast Accuracy, CSL, ITR, DIO, Cost Reduction, Stockout/Overstock %) |

## Dataset Summary

The project workflow uses four principal input datasets.

| Dataset | Description |
|---|---|
| `Daily_Demand_History.csv` | Historical daily demand records (172,161 rows across 2,117 SKUs and 4 warehouses from `2016-01-03` to `2016-11-23`), product identifiers, calendar information, and demand drivers |
| `Inventory_Master_FINAL.csv` | SKU master information (2,117 SKUs), product category, unit cost, lead time, ordering cost, and annual holding cost per unit |
| `Warehouse_Stock_FINAL.csv` | Current inventory positions by SKU and warehouse (2,769 SKU–warehouse records); warehouse identity is required for warehouse-level aggregation |
| `Supplier_Data_FINAL.csv` | Supplier information (2,117 SKU–supplier mappings) such as reliability, MOQ, and lead time used for supply-risk analysis |

The demand workflow also creates a merged/final demand dataset (`Final_Demand.csv`) for the inventory-planning stages.

## Project Architecture

```text
Historical Demand Data
        |
        v
Data Cleaning and EDA
        |
        v
Feature Engineering
        |
        v
Model Training and Evaluation
        |
        v
Random Forest Demand Forecast
        |
        v
Final Demand / Annual Demand
        |
        +-------------------------------+
        |                               |
        v                               v
ABC and Pareto Analysis           Inventory Master
        |                               |
        +---------------+---------------+
                        |
                        v
           Safety Stock, ROP and EOQ
                        |
                        v
             SKU-Level Inventory Alerts
                        |
                        v
           Warehouse Performance Summary
          /             |               \
         v              v                v
   Health Chart     Risk Heatmap    Replenishment Gap
                        |
                        v
             Kraljic Procurement Matrix
                        |
                        v
          Inventory Policy Recommendations
                        |
                        v
        Executive Supply Chain KPI Scorecard
```

## Exploratory Data Analysis

The demand forecasting workflow begins with exploratory analysis to understand data quality, demand distribution, and potential demand drivers.

### Analysis performed

- Data quality checks
- Missing-value analysis
- Duplicate detection
- Demand distribution analysis
- Warehouse distribution
- Product-category distribution
- Promotional impact analysis
- State-holiday and school-holiday impact analysis
- Correlation analysis
- Outlier detection

EDA helps identify skewed demand patterns and provides context for feature engineering and model evaluation.

## Feature Engineering

Predictive features (28 total predictors with 0 nulls) are created to represent calendar effects, historical demand patterns, and external demand drivers.

### Calendar features
- `Day`
- `Month`
- `Quarter`
- `Week`
- `DayOfWeek`
- Weekend flag (`IsWeekend`)

### Demand lag features
- Lag 1 (`Lag_1`)
- Lag 7 (`Lag_7`)
- Lag 14 (`Lag_14`)
- Lag 30 (`Lag_30`)

### Rolling features
- Rolling mean over 7 days (`RollingMean7`)
- Rolling mean over 14 days (`RollingMean14`)
- Rolling mean over 30 days (`RollingMean30`)
- Rolling standard deviation over 7 days (`RollingStd7`)
- Rolling standard deviation over 30 days (`RollingStd30`)

### External and operational drivers
- Promotions (`Promo`)
- State holidays (`StateHoliday`)
- School holidays (`SchoolHoliday`)
- Fuel price (`Petrol_price`)
- SKU-level and category-level demand statistics (`SKU_Mean_Demand`, `SKU_Median_Demand`, `SKU_Order_Frequency`, `Category_Mean_Demand`, `Category_Median_Demand`), where available

Feature engineering helps the model represent recurring patterns and differences between products.

## Demand Forecasting

### Models evaluated

| Model | Purpose |
|---|---|
| Linear Regression | Baseline linear model |
| Ridge Regression | Regularized linear baseline |
| Random Forest Regressor | Non-linear ensemble model selected as the final deployed model |
| Tuned XGBoost | Gradient-boosted tree model tuned via `TimeSeriesSplit` for comparison |

The target is evaluated in log-transformed demand space (`Log_Demand_Units = log1p(Demand_Units)`) to reduce the influence of the highly skewed demand distribution during model comparison. Predictions are inverse-transformed (`expm1`) when converting the forecast back to demand units.

### Forecasting pipeline

```text
Historical Demand
        |
        v
Data Preparation
        |
        v
Feature Engineering
        |
        v
Time-Based Train/Test Split
        |
        v
Model Training
        |
        v
Model Comparison
        |
        v
Selected Random Forest Model
        |
        v
Inverse Transformation to Demand Units
        |
        v
Final Demand Dataset
```

### Final model

Using a chronological train-test split at `2016-10-01` (**142,294** training records from `2016-01-03` to `2016-09-30` and **29,867** unseen test records from `2016-10-02` to `2016-11-23`), **Random Forest Regressor** was selected as the final deployed model because it achieved the lowest MAE (`0.2474`) and lowest WAPE (`5.40%`, corresponding to **94.60%** log-space forecast accuracy) alongside an $R^2$ of **0.9640**—virtually tied with Tuned XGBoost (`R² = 0.9647`, `WAPE = 5.43%`) and outperforming linear baselines by over 12 percentage points in $R^2$.

The trained model artifact is saved as `best_rf_demand_model.pkl`. The final demand output is saved as `Final_Demand.csv`.

## Model Evaluation

The following results are from the model-comparison run on the unseen Oct–Nov 2016 test set (`29,867` records), with metrics evaluated in **log-transformed target space**.

| Model | R² (log target) | RMSE (log target) | MAE (log target) | WAPE (log target) |
|---|---:|---:|---:|---:|
| Tuned XGBoost | 0.9647 | 0.3220 | 0.2485 | 5.43% |
| Random Forest *(Deployed)* | 0.9640 | 0.3250 | 0.2474 | 5.40% |
| Ridge Regression | 0.8434 | 0.6779 | 0.5075 | 11.08% |
| Linear Regression | 0.8434 | 0.6779 | 0.5075 | 11.08% |

### Top 5 Demand Drivers (Random Forest Feature Importance)

| Rank | Feature | Importance | Operational Role |
|---:|---|---:|---|
| 1 | `Open` | 62.13% | Separates zero-demand closed days from active warehouse operating days |
| 2 | `SKU_Mean_Demand` | 30.96% | Anchors each SKU's baseline demand scale |
| 3 | `SKU_Median_Demand` | 5.65% | Stabilizes baseline demand against promotional spikes |
| 4 | `Promo` | 0.49% | Captures promotional demand uplift |
| 5 | `Week` | 0.07% | Captures weekly/seasonal demand progression |

**Selection rationale:** Random Forest achieved the lowest MAE (`0.2474`) and lowest reported WAPE (`5.40%`) with an $R^2$ of `0.9640` (explaining 96.40% of log-demand variance), matching Tuned XGBoost (`R² = 0.9647`) while cutting error roughly in half compared to Ridge and Linear Regression (`R² = 0.8434`, `WAPE = 11.08%`).

**Metric interpretation:** These WAPE values are calculated in log space and must not be interpreted as ordinary unit-level/business-scale WAPE. Demand includes zero and very small actual values as well as extreme high-demand observations, so percentage-error metrics on the original scale can behave very differently. The figures above describe the specific model-comparison run and may change if the data, split, features, or model settings change.

## Inventory Optimization

The demand output is used to calculate inventory-planning parameters. The inventory optimization notebook contains Sections 9–13, covering ABC analysis, Safety Stock, ROP, EOQ, control insights, inventory monitoring, warehouse-level analysis, the Kraljic Matrix, policy recommendations, and the Executive Supply Chain KPI Scorecard.

### ABC Analysis

ABC Analysis prioritizes SKUs based on **Annual Consumption Value (ACV)**:

\[ACV = Annual\ Demand \times Unit\ Cost\]

| Category | SKU Count | SKU Share (%) | Value Share (%) | Interpretation |
|---|---:|---:|---:|---|
| A | 435 | 20.55% | 79.98% | High-value products requiring closer control |
| B | 492 | 23.24% | 15.02% | Medium-value products requiring periodic review |
| C | 1,190 | 56.21% | 5.00% | Lower-value products suitable for simpler controls |

The analysis produces a summary table and a bar-chart comparison of SKU share versus inventory-value contribution.

### Pareto Analysis

A Pareto chart ranks products by Annual Consumption Value and displays cumulative contribution to total inventory value.

Typical policy interpretation:

- **A-class products:** strict monitoring and tighter inventory control.
- **B-class products:** periodic review.
- **C-class products:** simplified controls where appropriate.

The actual category distribution depends on the input data and the classification logic used in the notebook.

### Safety Stock Calculation

Safety Stock provides a buffer against demand variability during supplier lead time.

The notebook uses the following model:

\[Safety\ Stock = Z \times \sigma_d \times \sqrt{LT}\]

Where:

- \(Z\) = service-level factor
- \(\sigma_d\) = standard deviation of daily demand
- \(LT\) = lead time in days

#### Service-level policy

| ABC Category | Service Level | Z-value |
|---|---:|---:|
| A | 99% | 2.33 |
| B | 95% | 1.65 |
| C | 90% | 1.28 |

Across the 2,117 SKUs, median Safety Stock is **277 units**. The notebook also compares Safety Stock by ABC category and displays the Top 20 SKUs by Safety Stock.

### Reorder Point (ROP)

ROP defines the inventory position at which replenishment should be initiated.

\[ROP = (Average\ Daily\ Demand \times Lead\ Time) + Safety\ Stock\]

Where:

- Average Daily Demand = average forecasted daily demand for a SKU
- Lead Time = supplier replenishment lead time in days
- Safety Stock = inventory buffer for uncertainty

Across the 2,117 SKUs, average ROP is **2,443 units** (median **1,329 units**; range **36 to 30,962 units**). The notebook analyzes average ROP by ABC category and ranks the **Top 20 SKUs by Reorder Point**. A high ROP means a larger replenishment trigger level; it does **not** automatically mean that a SKU is currently understocked. Current stock must be compared with the ROP separately.

### Economic Order Quantity (EOQ)

EOQ estimates an order quantity that balances ordering and annual holding costs.

\[EOQ = \sqrt{\frac{2DS}{H}}\]

Where:

- \(D\) = projected annual demand in units
- \(S\) = ordering cost per order
- \(H\) = holding cost per unit per year

Across the 2,117 SKUs, average EOQ is **1,511.96 units** (median **1,131 units**; range **206 to 9,794 units**), compared to a median supplier MOQ of **1,666 units** (with **64.86% of SKUs** having supplier MOQ above optimal EOQ). The notebook calculates EOQ by SKU, compares average EOQ across ABC categories, and presents the Top 20 EOQ SKUs.

### Inventory Control Insights

This section translates inventory parameters into visual explanations of inventory cost and stock behavior.

#### EOQ cost trade-off curves
For the six selected high-value products, the analysis visualizes:

- Ordering cost, which generally decreases as order quantity increases
- Holding cost, which generally increases as order quantity increases
- Total relevant cost
- The EOQ point, where the combined relevant cost is minimized under the model assumptions

#### Inventory depletion curves
For the selected high-value products, the curves illustrate:

- Current inventory position
- Daily demand/consumption rate
- Reorder Point
- Safety Stock
- Lead-time context
- The point at which replenishment should be considered

The notebook also presents a **Top 6 Products Inventory Control Summary** with Annual Demand, Safety Stock, ROP, and EOQ.

## Inventory Alerts and Monitoring

The notebook compares current stock with the calculated Safety Stock, ROP, and EOQ-related inventory parameters. Across 2,769 SKU–warehouse records, the initial alert table classifies inventory into three statuses:

| Status | Count | Notebook interpretation |
|---|---:|---|
| Critical | 470 | Current Stock is at or below ROP; immediate replenishment review is required |
| Warning | 458 | Current Stock is above ROP but within the warning band up to 1.2 × ROP |
| Healthy | 1,841 | Stock is outside the Critical and Warning conditions |

The SKU-level monitoring output is used to identify inventory requiring review. The warehouse-level extension adds an explicit Overstock category (**484 records**, leaving **1,357 Healthy records**) and a replenishment action label.

## Warehouse-wise Inventory Performance & Replenishment Dashboard

The enhanced inventory optimization workflow aggregates stock health by warehouse instead of limiting the analysis to individual SKU alerts.

### Warehouse-level summary

`Warehouse_Summary` provides the following KPIs for each warehouse:

| KPI | Interpretation |
|---|---|
| `SKU_Count` | Number of unique SKUs represented in the warehouse |
| `Total_Current_Stock` | Total on-hand stock across the warehouse records |
| `Total_ROP` | Sum of SKU-level reorder points |
| `Critical_Understock_SKUs` | Number of records classified as Critical / Understock |
| `Warning_SKUs` | Number of records classified as Warning |
| `Healthy_SKUs` | Number of records classified as Healthy |
| `Overstock_SKUs` | Number of records classified as Overstock |
| `Units_to_Replenish` | Total positive stock gap required to bring understocked records up to ROP |
| `Excess_Units_Above_ROP_EOQ` | Units above the ROP + EOQ review threshold |
| `Replenishment_Alert_SKUs` | Critical / Understock plus Warning records |
| `Critical_Understock_Pct` | Percentage of warehouse SKU records in Critical / Understock status |
| `Warning_Pct` | Percentage of warehouse SKU records in Warning status |
| `Healthy_Pct` | Percentage of warehouse SKU records in Healthy status |
| `Overstock_Pct` | Percentage of warehouse SKU records in Overstock status |
| `Total_Alert_Pct` | Combined percentage of Critical / Understock and Overstock records |

### Warehouse-wise performance breakdown

| Warehouse | SKU Pairs | Total Current Stock | Total ROP | Critical Understock % | Warning % | Healthy % | Overstock % | Total Alert % | Units to Replenish | Excess Units Above ROP+EOQ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `Whse_J` | 1,624 | 5,757,781 | 4,084,782 | 15.89% | 17.36% | 50.86% | 15.89% | 31.77% | 469,152 | 799,849 |
| `Whse_A` | 426 | 1,050,984 | 697,833 | 19.01% | 17.37% | 48.12% | 15.49% | 34.51% | 91,840 | 159,511 |
| `Whse_S` | 475 | 1,454,974 | 770,983 | 14.53% | 11.79% | 46.32% | 27.37% | 41.89% | 84,316 | 346,627 |
| `Whse_C` | 244 | 536,794 | 377,771 | 25.41% | 18.85% | 43.44% | 12.30% | 37.70% | 66,381 | 84,716 |

### Warehouse-level status logic

| Status | Condition | Operational interpretation |
|---|---|---|
| Critical / Understock | `Current_Stock <= Reorder_Point` | Replenishment review now |
| Warning | `Reorder_Point < Current_Stock <= 1.2 × Reorder_Point` | Monitor and plan replenishment |
| Overstock | `Current_Stock > Reorder_Point + EOQ` | Review excess stock and potential redistribution or purchase-plan changes |
| Healthy | Does not meet the preceding conditions | No immediate alert under this rule |

The `ROP + EOQ` threshold is a practical **overstock-review heuristic** used in this project, not a universal industry standard.

### Warehouse dashboard charts

The notebook creates the following inline visualizations:

1. **Warehouse-wise Inventory Health — stacked bar chart:** compares the number of Critical / Understock, Warning, Healthy, and Overstock SKU–warehouse records.
2. **Inventory Risk Heatmap by Warehouse:** highlights how inventory statuses are distributed across warehouses.
3. **Warehouse Replenishment Burden — horizontal bar chart:** compares the number of units needed to bring understocked records up to ROP.

### Warehouse-level CSV outputs

- `Warehouse_Inventory_Alerts.csv` — SKU/warehouse-level inventory status, stock gap, excess units, and replenishment alert.
- `Warehouse_Performance_Summary.csv` — aggregated warehouse KPIs and status percentages.

**Input requirement:** `Warehouse_Stock_FINAL.csv` must include a warehouse identifier such as `Warehouse`, `Warehouse_Name`, `Warehouse_ID`, `Warehouse_Code`, or `Warehouse_Location`. The notebook can also reconstruct warehouse names from `Warehouse_Whse_*` one-hot columns. If neither a warehouse identifier nor those flags exist, warehouse-level aggregation cannot be performed correctly.


## Procurement Analytics

### Kraljic Matrix

The Kraljic Matrix classifies SKUs on two dimensions:

1. **Profit Impact**, represented by Annual Consumption Value.
2. **Supply Risk**, estimated using supplier reliability.

In the notebook, supply risk is calculated as:

\[Supply\ Risk = 100 - Supplier\ Reliability\]

The scores are normalized and used to assign each SKU to a quadrant.

| Kraljic Category | SKU Count | SKU Share (%) | Profit Impact | Supply Risk | Typical strategic direction |
|---|---:|---:|---|---|---|
| Strategic | 80 | 3.78% | High | High | Long-term supplier partnerships and risk management |
| Leverage | 220 | 10.39% | High | Low | Bulk procurement and cost negotiation |
| Bottleneck | 451 | 21.30% | Low | High | Higher safety buffers and risk mitigation |
| Non-Critical | 1,366 | 64.53% | Low | Low | Simplified or automated replenishment |

The notebook visualizes the Kraljic Matrix, identifies top Strategic products, maps initial category-level policies, and exports the classification.

## Inventory Policy Recommendation Engine

The policy engine combines ABC classification with Kraljic category to map each SKU to an inventory-control recommendation.

### Inputs
- ABC Category
- EOQ
- Safety Stock
- Reorder Point
- Supplier reliability
- Kraljic Category

### Recommendation types represented in the workflow
- Continuous Review + Long-Term Contract (80 SKUs)
- EOQ Ordering + Weekly Review (220 SKUs)
- High Safety Stock + Backup Supplier (39 SKUs)
- Weekly Monitoring (96 SKUs)
- Periodic Review
- EOQ-Based Replenishment
- Additional Buffer Stock (125 SKUs)
- Monthly Review (367 SKUs)
- Supplier Development
- Bulk Ordering
- Backup Inventory (287 SKUs) and Simple Replenishment (903 SKUs)

The notebook provides a policy summary and a policy-distribution chart. Recommendations are rule-based decision support, not automatically executed purchase orders.

## Executive Supply Chain KPI Scorecard

Section 13 of `Inventory_Optimization.ipynb` consolidates forecasting, service-level, working-capital, cost, and warehouse-risk metrics into `Supply_Chain_KPI_Summary.csv`:

| KPI | Current Baseline | Optimized Target | Impact Summary |
|---|---|---|---|
| **1. Forecast Accuracy (Log 1 - WAPE)** | 94.60% (R² = 0.9640) | 94.60% (Random Forest) | Best WAPE (5.40%) & MAE (0.2474) among 4 ML models |
| **2. Cycle Service Level (CSL)** | 87.97% (Above SS) | 95.70% (Demand-Weighted) | +7.73% service buffer protection |
| **3. Inventory Turnover Ratio (ITR)** | 5.38x | 14.63x | +9.24x faster stock rotation |
| **4. Days of Inventory Outstanding (DIO)** | 67.8 days | 25.0 days | -42.8 days working capital freed |
| **5. Total Relevant Inventory Cost** | 257,753,713 (MOQ Baseline) | 193,905,567 (EOQ Policy) | 24.77% annual cost reduction |
| **6a. Critical Understock SKU %** | 16.97% (470 SKUs) | < 5.00% (Automated ROP Triggers) | Immediate replenishment alerts generated |
| **6b. Overstock SKU %** | 17.48% (484 SKUs) | < 10.00% (EOQ + Max Stock Cap) | Excess stock flagged for warehouse rebalancing |

## Key Business Insights

### Demand Planning
- Warehouse operating status (`Open`, 62.13% importance), SKU baseline demand (`SKU_Mean_Demand` and `SKU_Median_Demand`, 36.61% combined), promotional events (`Promo`), and calendar seasonality (`Week`) explain 96.40% of log-demand variance in the deployed Random Forest model (`WAPE = 5.40%`).
- Demand is highly skewed, so the evaluation scale and inverse transformation must be considered when interpreting forecast metrics.

### Inventory Management
- ABC and Pareto analysis help focus monitoring on products with a larger share of annual consumption value (20.55% A-class SKUs drive 79.98% of consumption value).
- SKU-level status checks identify 470 Critical records (711,689 units needed to reach ROP) and 484 Overstock records (1,390,703 excess units above `ROP + EOQ`).
- Warehouse aggregation highlights distinct operational priorities: `Whse_C` shows the highest understock rate (25.41%), while `Whse_S` holds the highest overstock share (27.37%).

### Safety Stock and Replenishment
- Demand variability and supplier lead time influence safety-stock requirements.
- ROP provides a replenishment trigger, while EOQ estimates an order quantity under the cost assumptions.
- Renegotiating supplier MOQs toward optimal EOQ levels (where 64.86% of SKUs currently have `MOQ > EOQ`) reduces annual ordering and holding costs by 24.77%.

### Procurement
- Strategic items (80 SKUs) call for stronger supplier relationship management.
- Bottleneck items (451 SKUs) require additional buffers and risk-mitigation plans.
- Kraljic classification links supplier risk and inventory value to differentiated policies.

### Cost and Operational Control
- EOQ trade-off curves illustrate the relationship between ordering and holding costs.
- Inventory depletion curves show when stock is expected to reach its reorder threshold under the modeled consumption rate.
- Warehouse replenishment-gap analysis estimates the units needed to bring understocked records up to ROP; this is not necessarily the final purchase-order quantity.

## Final Analytical Outputs

The notebooks generate or display the following analytical outputs when the relevant cells are executed.

| Output | Purpose |
|---|---|
| `Final_Demand.csv` | Merged demand output used for inventory planning |
| `ABC_Analysis.csv` | SKU annual demand, unit cost, annual consumption value, and ABC category |
| `Safety_Stock.csv` | SKU-level safety-stock calculation |
| `ROP_Analysis.csv` | SKU-level reorder point analysis |
| `EOQ_Analysis.csv` | SKU-level EOQ and inventory-cost parameters |
| `Inventory_Status_Analysis.csv` | Inventory monitoring / top stock-gap output from the existing alert section |
| `Warehouse_Inventory_Alerts.csv` | SKU/warehouse-level status, stock gap, excess units, and replenishment alert |
| `Warehouse_Performance_Summary.csv` | Warehouse-level inventory-health and replenishment KPIs with status percentages |
| `Kraljic_Matrix_Analysis.csv` | SKU-level Kraljic category and procurement-risk fields |
| `Inventory_Policies.csv` | SKU-level policy recommendations |
| `Supply_Chain_KPI_Summary.csv` | Executive KPI scorecard comparing baseline vs. optimized targets across accuracy, CSL, ITR, DIO, cost, and stock alerts |
| `best_rf_demand_model.pkl` | Trained Random Forest model artifact |

The notebook also displays tables and plots for ABC/Pareto analysis, Safety Stock, ROP, EOQ, EOQ cost trade-offs, inventory depletion, inventory status, warehouse health, warehouse risk, replenishment burden, Kraljic classification, and policy distribution.

## Repository Structure

The structure below reflects the intended project organization. Include generated CSVs and image files in the repository only if they have been exported and committed.

```text
AI-Driven-Demand-Forecasting-and-Inventory-Optimization-for-Multi-Warehouse-Supply-Chains/
│
├── .streamlit/
│   └── config.toml
│
├── data/
│   ├── Daily_Demand_History.csv
│   ├── Inventory_Master_FINAL.csv
│   ├── Warehouse_Stock_FINAL.csv
│   └── Supplier_Data_FINAL.csv
│
├── notebooks/
│   ├── Demand_Forcasting.ipynb
│   └── Inventory_Optimization.ipynb
│
├── outputs/
│   ├── Final_Demand.csv
│   ├── ABC_Analysis.csv
│   ├── Safety_Stock.csv
│   ├── ROP_Analysis.csv
│   ├── EOQ_Analysis.csv
│   ├── Inventory_Status_Analysis.csv
│   ├── Warehouse_Inventory_Alerts.csv
│   ├── Warehouse_Performance_Summary.csv
│   ├── Kraljic_Matrix_Analysis.csv
│   ├── Inventory_Policies.csv
│   ├── Supply_Chain_KPI_Summary.csv
│   └── best_rf_demand_model.pkl
│
├── images/
│   ├── correlation_heatmap.png
│   ├── model_comparison.png
│   ├── actual_vs_predicted_rf.png
│   ├── feature_importance.png
│   ├── abc_bar_chart.png
│   ├── pareto_chart.png
│   ├── safety_stock_distribution.png
│   ├── reorder_point_distribution.png
│   ├── eoq_distribution.png
│   ├── eoq_tradeoff_curve.png
│   ├── inventory_depletion_curve.png
│   ├── inventory_status_distribution.png
│   ├── warehouse_inventory_health.png
│   ├── warehouse_inventory_risk_heatmap.png
│   ├── warehouse_replenishment_gap.png
│   ├── kraljic_matrix.png
│   └── inventory_policy_distribution.png
│
├── app.py
├── requirements.txt
└── README.md
```


## Technologies Used

- Python 3.11
- Pandas
- NumPy
- Scikit-learn
- Random Forest Regressor
- XGBoost
- Matplotlib
- Seaborn
- Jupyter Notebook

## How to Run

1. **Clone or download the repository:**
   ```bash
   git clone [https://github.com/SagarPanchal-com/AI-Driven-Demand-Forecasting-and-Inventory-Optimization-for-Multi-Warehouse-Supply-Chains.git](https://github.com/SagarPanchal-com/AI-Driven-Demand-Forecasting-and-Inventory-Optimization-for-Multi-Warehouse-Supply-Chains.git)
   cd AI-Driven-Demand-Forecasting-and-Inventory-Optimization-for-Multi-Warehouse-Supply-Chains
   ```

2. **Create and activate a Python virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate        # On Windows: venv\Scripts\activate
   ```

3. **Install the required libraries:**
   ```bash
   pip install pandas numpy scikit-learn xgboost matplotlib seaborn jupyter streamlit plotly
   ```

4. **Verify input datasets:** Keep the four raw CSV files (`Daily_Demand_History.csv`, `Inventory_Master_FINAL.csv`, `Warehouse_Stock_FINAL.csv`, and `Supplier_Data_FINAL.csv`) inside the `data/` directory.

5. **Run `notebooks/Demand_Forcasting.ipynb` first:** Execute all cells in order from top to bottom to engineer features, benchmark candidate models, and export `outputs/Final_Demand.csv` along with `outputs/best_rf_demand_model.pkl`.

6. **Run `notebooks/Inventory_Optimization.ipynb` second:** Execute all cells in order after Step 5 completes (later inventory sections depend on variables and outputs created earlier) to generate ABC, Safety Stock, ROP, EOQ, Warehouse Alerts, Kraljic Matrix, and KPI summary CSVs under `outputs/` and diagnostic plots under `images/`.

7. **Verify Streamlit theme configuration:** Ensure `.streamlit/config.toml` is saved in the repository root so the dashboard renders in light mode regardless of OS dark-mode settings.

8. **Launch the interactive Streamlit dashboard:**
   ```bash
   streamlit run app.py
   ```

## Assumptions and Interpretation Notes

- **Demand scale:** The target is log-transformed during model comparison. Reported log-space metrics should not be presented as original-unit forecasting errors.
- **Safety Stock:** The formula shown uses the standard-deviation-of-demand and square-root-of-lead-time formulation. Its assumptions should be reviewed if lead-time variability or demand/lead-time dependence is material.
- **ROP:** The calculation uses average daily demand, lead time, and Safety Stock.
- **EOQ:** The classical EOQ formula assumes stable demand and cost inputs; real procurement constraints such as MOQ, pack sizes, capacity, and supplier constraints may require adjustment.
- **Overstock flag:** `Current_Stock > ROP + EOQ` is used as a review heuristic. It does not independently prove that stock is obsolete or financially excessive.
- **Replenishment gap:** `Units_to_Replenish` measures the positive gap to ROP. It is not automatically equal to the order quantity; EOQ, MOQ, open purchase orders, and operational constraints may also affect an order.
- **Warehouse identity:** Correct warehouse-level outputs require an actual warehouse identifier or the supported `Warehouse_Whse_*` flags. One-hot flags should represent one warehouse per record for the reconstruction logic to be unambiguous.
- **Generated outputs:** Output files and figures appear only after the relevant notebook cells execute successfully with compatible inputs.
- **Decision support:** This is an analytical project. Its rules and recommendations do not automatically execute procurement or warehouse transactions.

## Project Outcomes

The project integrates:

- Demand forecasting using Random Forest (`R² = 0.9640`, `WAPE = 5.40%` on unseen test data)
- Feature engineering and demand-pattern analysis across 28 engineered predictors
- Comparison of Linear Regression, Ridge Regression, Random Forest, and Tuned XGBoost
- ABC inventory classification
- Pareto analysis
- Safety Stock planning
- Reorder Point calculation
- EOQ calculation and cost trade-off visualization
- Inventory depletion analysis
- SKU-level inventory health monitoring
- Warehouse inventory alerts
- Warehouse performance summary
- Replenishment alerts and stock-gap estimation
- Procurement risk assessment
- Kraljic Matrix analysis
- Inventory policy recommendation engine
- Executive KPI benchmarking (Forecast Accuracy, CSL, ITR, DIO, relevant inventory cost savings, and stockout/overstock rates)
- End-to-end supply chain decision support

## Author

**Sagar Panchal**  
B.Tech — Production & Industrial Engineering  
National Institute of Technology Kurukshetra
