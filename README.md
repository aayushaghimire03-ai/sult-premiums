# SULT Premiums

A Streamlit dashboard for calculating annual net premiums for life insurance
and annuity products using mortality rates from the Society of Actuaries
Standard Ultimate Life Table (SULT).

## Features

- Calculates premiums for term, endowment, and whole life insurance.
- Displays annual mortality rates by age.
- Records policy purchase requests in a local SQLite database.
- Provides an administrative dashboard with policy totals and records.

## Calculation assumptions

- Premiums are paid at the beginning of each policy year, while the insured
  person is alive.
- Death benefits are paid at the end of the year of death.
- Annual net premiums are calculated using actuarial equivalence.
- The interest rate is entered as an annual effective rate.

## Requirements

- Python 3.9 or later
- The mortality workbook at `data/SULT.xlsx`

## Setup

1. Clone this repository and change into its directory.
2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

   On Windows, activate it with `.venv\Scripts\activate`.

3. Install the project dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create `.streamlit/secrets.toml` with an administrator password:

   ```toml
   [admin]
   password = "replace-with-a-strong-password"
   ```

   Do not commit this file. It is excluded by `.gitignore`.

## Run the dashboard

From the project directory, start the app with:

```bash
streamlit run app.py
```

The client-facing premium calculator opens first. Use the **Admin** page in
Streamlit's sidebar to access the administrative dashboard.

Policy records are stored in the local `insurance.db` SQLite database, which
is created automatically and excluded from version control. The local database
and administrator secret are intentionally not included in this repository.

## Project structure

```text
.
├── app.py                   # Client-facing premium calculator
├── database.py              # SQLite policy storage
├── data/
│   └── SULT.xlsx            # Mortality table input
├── pages/
│   └── 1_Admin.py           # Administrative dashboard
├── pricing/
│   └── calculations.py      # Mortality and premium calculations
└── requirements.txt
```
