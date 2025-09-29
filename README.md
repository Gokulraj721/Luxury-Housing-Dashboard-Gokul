# 🏠 Luxury Housing Dashboard Project

## 📊 Overview

This project analyzes luxury housing trends in Bangalore using Python preprocessing, SQL validation, and Power BI dashboards. It delivers insights into buyer behavior, builder performance, and regional market dynamics.

---

## 🗂️ Folder Structure

luxury_housing_project/ 
├── README.md 

├── Dashboard_Explanation.docx 

├── /Data/ │ 

├── Luxury_Housing_Bangalore.csv 
 └── Luxury_Housing_Enriched.csv 

├── /Output/ |

├── Luxury_Housing_Dashboard.pbix 
 └── Luxury_Housing_Dashboard.pdf 

├── /Scripts/ │ 
├── luxury_cleaning.py 
 └── luxury_validation.sql


Code :

## 🐍 Python Preprocessing (`luxury_cleaning.py`)

- Loaded and inspected raw dataset
- Cleaned `Ticket_Price_Cr` by removing ₹, Cr, and formatting issues
- Standardized categorical fields (`Configuration`, `Buyer_Type`, etc.)
- Derived new columns:
  - `Price_Per_Sqft`, `Possession_Delay_Months`, `Amenity_Connectivity_Ratio`, `Traffic_Burden_Index`
  - Flags: `Is_CXO`, `Is_NRI`, `Is_Startup_Founder`, `Is_Luxury_Tier`
- Filled missing values using median strategy
- Exported enriched dataset for Power BI

---

## 🧾 SQL Validation (`luxury_validation.sql`)

- Counted nulls across key fields
- Added `Is_Validated` flag for clean rows
- Created `luxury_housing_issues` table for audit
- Created `vw_validated_housing` view for dashboard use

---

## 📈 Power BI Dashboard

### Sheet 1: Buyer Behavior

- KPI Cards: Avg Connectivity, Avg Unit Size, Avg Ticket Price
- Buyer Type Distribution: Pie chart
- Possession Status vs Buyer Type: Clustered column
- Configuration Demand: Bar chart
- Ticket Price Trend: Line chart by quarter
- Sales Channel Efficiency: 100% stacked column

### Sheet 2: Builder & Regional Insights

- Matrix Table: Builder × Quarter × Ticket Price
- Amenity Score Distribution: Stacked bar
- Avg Ticket Price by Configuration and Sales Type: Bar chart
- Amenity vs Price by Possession Status: Scatter plot
- Sales Channel Contribution: Bar chart with Buyer Comments tooltip
- Map Visual: *Luxury Hotspots in Bangalore*
- Drill-through Page: Builder-level project details with buyer comments

---

## 💬 Buyer Comments Integration

- Added as tooltips in:
  - Sales Channel Contribution
  - Amenity vs Price scatter plot
  - Avg Ticket Price bar chart
- Used small multiples to segment visuals by `Buyer_Type` and `Sales_Channel`
- Drill-through page shows full comments per builder/project

---

## 🎯 Panel Questions Coverage

| # | Question | Answered In |
|---|----------|-------------|
| 1 | Market Trends | Line chart (Sheet 1) |
| 2 | Builder Performance | Matrix & bar chart (Sheet 2) |
| 3 | Amenity Impact | Scatter plot (Sheet 2) |
| 4 | Booking Conversion | Stacked column (Sheet 2) |
| 5 | Configuration Demand | Bar chart (Sheet 1) |
| 6 | Sales Channel Efficiency | Stacked column + comments (Sheet 1) |
| 7 | Quarterly Builder Contribution | Matrix table (Sheet 2) |
| 8 | Possession Status Analysis | Clustered column (Sheet 1) |
| 9 | Geographical Insights | Map visual (Sheet 2) |
| 10 | Top Performers | KPI cards + Drill-through |

---

## 📁 Files Included

- `Luxury_Housing_Dashboard.pbix` – Power BI file
- `Luxury_Housing_Dashboard.pdf` – Exported dashboard
- `Dashboard_Explanation.docx` – Word walkthrough
- `luxury_cleaning.py` – Python preprocessing script
- `luxury_validation.sql` – SQL validation script
- `/Data/` – Raw and cleaned datasets
- `/Screenshots/` – Visual previews (optional)

---

## 🧭 How to View

1. Open `Luxury_Housing_Dashboard.pbix` in Power BI Desktop
2. Use slicers to filter by:
   - Builder, Quarter, Micro Market, Configuration, Possession Status
3. Hover over visuals to read buyer comments
4. Right-click builder names → Drill-through to project details

---

## 👤 Author

**Gokul Raj**  
Data Analyst | Dashboard Designer | Workflow Optimizer
