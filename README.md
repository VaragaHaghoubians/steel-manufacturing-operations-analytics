# Steel Manufacturing Operations Analytics

## Main findings (synthetic data)

- The two welding machines have the lowest OEE: 66.8% for WELD_01 and 67.0% for WELD_10HEAD. Overall OEE is 74.4%.
- Production reached 90.8% of the planned quantity.
- Setup is the largest time loss, 40.7% of all lost time. Together with material shortages and tool changes it makes up 72.9%.
- Welding defects are the largest scrap category, 27.2% of all scrap.

The data comes from a simulator, and some of these problems were built into it on purpose.
More detail is in the [management summary](reports/manufacturing_summary.md).

## Interactive dashboard

![HTML dashboard: OEE, production attainment, downtime Pareto and scrap Pareto, synthetic data](dashboard/screenshot.png)

Download [dashboard/index.html](dashboard/index.html) and open it in a browser. It filters by date,
machine, operation, shift and product. The screenshot shows this HTML dashboard with synthetic data.
A [Power BI project](dashboard/README.md#power-bi-project) with matching measures is included as text files;
it has not been opened in Power BI Desktop yet.

## Overview

A Python project simulating a small steel fabrication plant with **Pressing →
Spot Welding → Machining → Inspection → Packaging**. Python turns six months of
machine-shift observations into production, downtime, scrap, cycle-time, and OEE analysis.

**This project uses synthetic data and is inspired by common manufacturing workflows.
It contains no confidential company data.** It is an independent portfolio
demonstration, not a claim of real plant improvements or past employer deliverables.

## Business Problem

Identify capacity constraints, track production attainment, investigate scrap and
downtime, compare shifts, and support an operations manager's improvement priorities.
Seven notebooks connect each calculation to a business question.

## Manufacturing Process

| Operation | Machines |
|---|---|
| Pressing | PRESS_600T, PRESS_60T |
| Spot Welding | WELD_01, WELD_10HEAD |
| Machining | LATHE_01 |
| Inspection | INSPECT_01 |
| Packaging | PACK_01 |

Parallel machines are pooled when screening operation capacity. Machine-shift records
are independent: the simulator does **not** track the same parts through the process,
model WIP, or enforce transfer balances. Summing all stage outputs does not give shipped units.

## Dataset

The default generator uses seed 42, January 1–June 29, 2025 (180 calendar days), three
shifts and seven machines: **3,780 observations**. It covers Bracket, Housing, and Support
products, setup, downtime, attributed defects, material batch, grade, and team.
See [data dictionary](docs/data_dictionary.md) and [simulation design](docs/project_brief.md).

## Key KPIs

| KPI | Definition |
|---|---|
| Production attainment | Actual quantity / planned quantity |
| Scrap rate | Scrap quantity / actual quantity |
| Availability | Runtime / planned production time |
| Performance | Ideal production minutes/runtime |
| Quality | Good quantity / actual quantity |
| OEE | Availability × performance × quality |
| Cycle time | Actual-unit-weighted seconds per unit |
| Capacity screen | Good units per scheduled hour, with parallel machines pooled |

[Methodology](docs/methodology.md) defines aggregation, setup losses, and interpretation.

## Analysis

1. Understand observation grain and product mix.
2. Normalize fields and validate time, count, and capacity balances.
3. Compare plan vs. actual by day, week, shift, machine, and operation.
4. Identify scrap concentrations by defect, machine, shift, and product.
5. Analyze downtime Pareto and machine-level OEE.
6. Screen operation capacity and cycle-time variability.
7. Present management findings and recommended investigations.

## Key Findings

Exact computed findings appear in [the management summary](reports/manufacturing_summary.md)
and [metrics.json](reports/metrics.json). Welding speed loss, PRESS_600T downtime and
night-shift variability are intentionally built into the simulator. Rankings and shares
are calculated from the resulting records, rather than hard-coded as analytical results.
They support a demonstration of investigation priorities, not causal conclusions.

## Visualizations

![OEE by machine](reports/figures/oee_by_machine.png)
![Downtime Pareto](reports/figures/downtime_pareto.png)
![Scrap by defect](reports/figures/scrap_by_defect.png)
![Production plan versus actual](reports/figures/production_plan_vs_actual.png)

## Tools Used

Python, Pandas, NumPy, Matplotlib and Jupyter. The dashboard uses plain HTML, CSS and
JavaScript. The Power BI project uses TMDL, DAX and Power Query. Openpyxl exports an Excel
workbook for optional follow-up analysis. ReportLab produces a management PDF.
No ML or predictive maintenance is required in version one.

## Repository Structure

```text
steel-manufacturing-operations-analytics/
├── README.md, requirements.txt, .gitignore, LICENSE
├── data/raw/manufacturing_data.csv
├── data/processed/       # clean data, KPI CSVs, Excel export
├── notebooks/           # seven executed business-question notebooks
├── src/                 # short Python scripts for each step
├── reports/             # figures, management summary PDF/Markdown, metrics JSON
├── docs/                # schema, methodology, KPI examples, validation
├── dashboard/           # interactive HTML dashboard, Power BI project
└── tests/               # four simple calculation and data checks
```

## How to Run

Python 3.10+ required. From the extracted repository in PowerShell:
```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe .\src\main.py
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
Start-Process .\reports\manufacturing_summary.pdf
Start-Process .\dashboard\index.html
```
Optional notebook environment:
```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-notebooks.txt
.\.venv\Scripts\python.exe -m jupyterlab
```
To change the simulation, edit `DAYS` and `SEED` near the top of `src/main.py`, then run it again.
Reports are regenerated. The capacity screen assumes the simulator's 450-minute shift;
validate that assumption before supplying external data. Tests and verification details are in
[docs/validation.md](docs/validation.md).

## Limitations

Synthetic data; no real savings; independent stage observations; dominant-category
defect/downtime attribution; fixed team-shift association; simplified product mix and
no production-flow model. High output at one stage does not prove downstream throughput.
Zero-output rows are supported with undefined quality and OEE where appropriate.

## Future Improvements

Add event-level losses, product routing and WIP, and validate rates with operations.
Check the Power BI project in Power BI Desktop. Public steel-defect
analysis and predictive maintenance are separate optional projects.

## Data Sources

Primary data is generated locally by `src/generate_data.py`.
This simulated process does not merge any public dataset. See [sources and attribution](docs/data_sources.md).
MIT license covers this project code and its synthetic data, not third-party datasets.
