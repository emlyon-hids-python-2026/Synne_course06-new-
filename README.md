# MedicStore Sales Analysis

This project is a Python homework assignment based on the MedicStore sales data.
MedicStore operates across Europe, and the homework focuses on sales, profitability,
discount monitoring, quantities, and country-level performance reporting for
2016 to 2020.

The main goal is to replace a manual Excel-based workflow with an automated,
reproducible data consolidation and analysis pipeline that can be shared with
company users.

## Project Objectives

### 1. Consolidate the datasets

The analysis combines:

- `Sales_MedicStore_part1.csv`
- `Sales_MedicStore_part2.csv`
- `Mapping.xlsx`

The sales files are assembled into one table, enriched with the mapping data,
and used to calculate `total sales` as quantity multiplied by unit price.
The consolidated result is exported to `data/total_sales.xlsx`.

### 2. Answer technical questions

The project reports:

- The number of rows and columns in each source dataset and in the final dataset
- The column names in the final dataset
- The first five and last five records
- A statistical description of the numeric data

The row and column counts are exported to `data/question_1.xlsx`. The statistical
description is exported to `data/question_5.xlsx`; column names and the first
and last records are printed by the script.

### 3. Answer business questions

The operational analysis calculates:

- The total number of unique orders
- The total sales amount
- The three customers with the highest order counts
- Total sales for France
- France's percentage share of global sales

The total number of orders, global and France sales totals, and France's sales
share are exported to `data/business_analysis.xlsx`. The top three customers
are calculated and printed by the script.

## Data Download

The data can be downloaded automatically with:

```powershell
cd scripts
uv run download_data.py
cd ..
```

The script downloads the MedicStore files from the course dataset repository and
saves them in `data/`.

On macOS or Linux, the equivalent command is:

```bash
cd scripts && uv run download_data.py && cd ..
```

The files can also be downloaded manually from Brightspace and placed in `data/`.

## Running the Analysis

Install the project environment:

```bash
uv sync
```

Run the MedicStore sales analysis:

```bash
uv run scripts/sales_medicstore.py
```

## Optional Analysis

The repository also includes `scripts/hospital_analysis.py`, which consolidates
hospital visit, patient, and department datasets. It produces
`data/final_patient_report.xlsx` and visualizes visits by gender and department.

```bash
uv run scripts/hospital_analysis.py
```

## Project Structure

- `data/`: source datasets and generated Excel reports
- `notebooks/`: Jupyter notebooks
- `scripts/download_data.py`: downloads the dataset
- `scripts/sales_medicstore.py`: consolidates and analyzes the MedicStore data
- `scripts/hospital_analysis.py`: optional visit and department analysis
- `src/`: Python package source

## Technologies

- Python
- pandas
- openpyxl
- matplotlib
- uv

## Author

Synne Masdal  
synne.masdal@edu.em-lyon.com
