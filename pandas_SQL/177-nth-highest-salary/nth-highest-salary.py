import pandas as pd

def nth_highest_salary(employee: pd.DataFrame, N: int) -> pd.DataFrame:
    

    df= employee['salary'].drop_duplicates().sort_values(ascending= False)
    if len(df)<N or N<1:
        return pd.DataFrame({ f'getNthHighestSalary({N})':[None]})
    return pd.DataFrame({ f'getNthHighestSalary({N})':[df.iloc[N-1]]})
