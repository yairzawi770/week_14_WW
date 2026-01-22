import numpy as np
import pandas as pd
from pandas import DataFrame



def risk_level (df):
    df["risk_level"] = df["range_km"].apply(
        lambda x: "low" if x < 20 else ("medium" if 21 < x < 100 else "high" if 101 < x < 300 else "extreme")
    )
    return df

def unknown(df):
    df = df.fillna({"manufacturer": "Unknown"})
    return df
