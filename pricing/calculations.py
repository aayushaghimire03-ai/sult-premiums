import numpy as np
import pandas as pd

def load_mortality_data():
    df = pd.read_excel(
        "data/SULT.xlsx",
        sheet_name = "Single Life",
        header=2,
        usecols = "A:E"
    )
    df["x"] = df["x"].astype(int)
    df["qx"] = df["qx"].astype(float)
    return df
# to get qx,
def get_qx(df, age):
    mortality = df.loc[
        df["x"] == age, "qx"
    ]
    if mortality.empty:
        mortality = 1

    return float(mortality.iloc[0])

# To calculate tpx,
def survival_probability(df, age, years):

    probability = 1.0

    for k in range(years):

        qx = get_qx(df, age + k)

        probability *= (1 - qx)

    return probability

# To calculate benefits:

def epv_death_benefit(df, age, term, interest_rate):

    v = 1 / (1 + interest_rate)
    epv = 0

    for k in range(term):

        survival = survival_probability(df, age, k)
        qx = get_qx(df, age + k)

        epv += v**(k+1) * survival * qx

    return epv


def epv_maturity_benefit(df, age, term, interest_rate):

    v = 1 / (1 + interest_rate)

    survival = survival_probability(df, age, term)

    return v**term * survival


def epv_benefits(df, age, interest_rate,
                 insurance_type, term=None):

    if insurance_type == "term":

        return epv_death_benefit(
            df, age, term, interest_rate
        )

    elif insurance_type == "endowment":

        death_epv = epv_death_benefit(
            df, age, term, interest_rate
        )

        maturity_epv = epv_maturity_benefit(
            df, age, term, interest_rate
        )

        return death_epv + maturity_epv

    elif insurance_type == "whole life":

        max_age = int(df["x"].max())
        calculation_term = max_age - age

        return epv_death_benefit(
            df, age, calculation_term, interest_rate
        )

    else:
        raise ValueError("Invalid insurance type")

def epv_premiums(df, age, term, interest_rate):

    v = 1 / (1 + interest_rate)

    epv = 0

    for k in range(term):

        survival = survival_probability(df, age, k)

        epv += (v ** k) * survival

    return epv


def calculate_premium(
    df,
    age,
    term,
    sum_assured,
    insurance_type,
    interest_rate=0.05
):

    max_age = int(df["x"].max())

    if age not in df["x"].values:
        raise ValueError("Invalid issue age")

    if sum_assured <= 0:
        raise ValueError("Sum assured must be positive")

    if insurance_type in ["term", "endowment"]:

        if term is None or term < 1:
            raise ValueError("Term must be positive")

        if age + term - 1 > max_age:
            raise ValueError(
                "Policy extends beyond available mortality data"
            )

    elif insurance_type == "whole life":

        term = max_age - age + 1

    else:
        raise ValueError("Invalid insurance type")

    benefit_epv = epv_benefits(
        df=df,
        age=age,
        interest_rate=interest_rate,
        insurance_type=insurance_type,
        term=term
    )

    premium_epv = epv_premiums(
        df, age, term, interest_rate
    )

    annual_premium = (
        sum_assured * benefit_epv / premium_epv
    )

    return annual_premium

