# Dashboard

All figures are **synthetic**. They come from the simulator in this repository, not from a real plant.

## HTML dashboard

![HTML dashboard with no filters applied, synthetic data](screenshot.png)

Download `index.html` and open it in a browser. It is one file with the data inside, so it
needs no server, internet connection or installation.

- Filters: date range, machine, operation, shift and product. Machine, operation, shift and
  product accept several choices.
- Charts: production attainment over time, OEE by machine, operation, shift or product,
  downtime Pareto (with setup as its own category) and scrap Pareto.
- Every chart has a data table under it.

Ratios are recalculated from summed quantities and times after each filter change, as
[docs/methodology.md](../docs/methodology.md) defines. OEE percentages are never averaged.
Quantities are process-stage completions, not shipped units.

| File | Purpose |
|---|---|
| `index.html` | The finished dashboard. Generated, so do not edit it by hand |
| `template.html` | Layout, calculations and charts |
| `../src/dashboard.py` | Puts the clean records into the template |
| `screenshot.png` | Browser screenshot of `index.html` with no filters |

`src/main.py` rebuilds `index.html`. To rebuild only the dashboard, run:

```powershell
.\.venv\Scripts\python.exe .\src\dashboard.py
```

## Power BI project

`powerbi/SteelOperations.pbip` is a Power BI project saved as text: a data model (TMDL), DAX
measures that follow `src/kpi.py`, and one report page.

**Status: not yet opened in Power BI Desktop.** The files were written as text and checked
without Power BI. The model loads in Microsoft's Tabular Object Model library, the Power Query code
parses, and the report files pass Microsoft's report validator and JSON schemas. The DAX has
not been run and the page has not been seen. The screenshot above is the HTML dashboard.

### Model

`Production` holds one row per date, shift and machine. `Lost Time` holds downtime by reason,
plus setup as its own reason. Both are filtered by `Date`, `Machine` (with operation), `Shift` and `Product`.

### First check in Power BI Desktop

1. Open `powerbi/SteelOperations.pbip` and select **Refresh**. If asked to sign in to the
   data source, choose **Anonymous**. The data is read from this repository's public `main`
   branch. To use another copy, change the `DataSource` parameter.
2. Clear all slicers and compare the cards with `reports/metrics.json`:

   | Measure | Expected |
   |---|---|
   | OEE | 74.4% |
   | Availability | 87.7% |
   | Performance | 87.0% |
   | Quality | 97.5% |
   | Production Attainment | 90.8% |
   | Scrap Rate | 2.5% |
   | Lost Hours | 3,500 |

3. Select machine `WELD_01`. OEE should be 66.8%.
4. Check that Setup leads the downtime Pareto at 40.7%, Welding defect leads the scrap Pareto
   at 27.2%, and both cumulative lines end at 100%.
5. Check that all five slicers change every card and chart.

Update the status above after these checks pass.
