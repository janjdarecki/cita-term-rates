# CITA versus the realised overnight rate

A notebook on CITA, the Danish krone term rate, which is built from banks' quotes for DESTR swaps that rarely trade. Over 2023 to 2026 it compares each CITA fixing with the overnight rate its swaps referenced, realised afterwards (T/N up to 2025, DESTR from 2026), after setting CITA against CIBOR and compounded DESTR. It then sets that gap against the OIS benchmark in Lloyd (2018) and controls for rate expectations using the slope of the CITA curve.

## Contents

| File | What |
|---|---|
| `cita_term_rates.ipynb` | The analysis, conclusions at the top |
| `fetch_data.py` | Downloads the public inputs into `data/raw/` and writes `data/raw/MANIFEST.json` (URL, time, size, SHA-256) |
| `data/dfbf/` | CITA, CIBOR and T/N fixings from DFBF (not included, see Data) |
| `requirements.txt` | Python packages |

## How to run

```
pip install -r requirements.txt
python fetch_data.py          # optional: the notebook runs it if data/raw/ is missing
jupyter notebook cita_term_rates.ipynb
```

Run the notebook from this folder.

## Data

- Public, from Danmarks Nationalbank's tables on Statistics Denmark's StatBank (DNRENTD): CD rate, current-account rate, lending rate, DESTR, preDESTR.
- Not public: daily CITA, CIBOR and tom/next fixings since October 2019, supplied on request by the Danish Financial Benchmark Facility (DFBF). Place `CITA all tenors.xlsx`, `CIBOR all tenors.xlsx` and `TomNext.xlsx` in `data/dfbf/`. DFBF's licence restricts redistribution of the raw files.
- Typed in, with page references: figures from the WGCT's *Analysis of interest rate benchmarks* (October 2026) and Lloyd (2018), Bank of England Staff Working Paper No. 709.

`data/raw/` and `data/dfbf/` are excluded from version control.
