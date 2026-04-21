import pandas as pd

def find_investments(insurance: pd.DataFrame) -> pd.DataFrame:
    cond1 = insurance.groupby('tiv_2015')['tiv_2015'].transform('count')>1
    cond2 = insurance.groupby(['lat','lon'])['lat'].transform('count')==1
    result = round(insurance[cond1 & cond2]['tiv_2016'].sum(),2)
    return pd.DataFrame({'tiv_2016': [result]})
