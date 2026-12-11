\# Week 13 Class 5 — Well Health Dashboard



\## Project Overview



This project generates a repeatable 2x2 dashboard using fictional daily data for two oil wells over 42 days.



The dashboard displays:

\- Oil production rate trends (bpd).

\- Pressure trends (psi), using a logarithmic scale.

\- Total simulated downtime (hours) per well.

\- Correlations between pressure, production rate and downtime.



\*\*Note:\*\* This is synthetic training data, not actual oilfield operating data.



\## Project Structure



\- `code/` — Python dashboard script.

\- `data/` — Dataset and data documentation.

\- `outputs/` — Generated PNG and PDF dashboards.

\- `tests/` — Self-check tests.

\- `submission/` — Project findings.



\## Requirements



Python 3, pandas, NumPy, matplotlib and pytest.



\## Run the Dashboard



From the repository root:



```bash

python dayfour/code/assessment\_starter.py --input dayfour/data/synthetic\_well\_daily.csv --output-dir dayfour/outputs

```



\## Run Tests



```bash

python -m pytest dayfour/tests/ -v

```



\## Generated Outputs



\- `well\_health\_dashboard.png`

\- `well\_health\_dashboard.pdf`



Both files are saved in the selected output directory.

