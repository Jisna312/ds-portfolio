import pandas as pd

def consecutive_numbers(logs: pd.DataFrame) -> pd.DataFrame:
    
    logs = logs[
        (logs['num']==logs['num'].shift(1)) &
        (logs['num']==logs['num'].shift(2))
    ]
    logs = logs[['num']].drop_duplicates().rename(columns={'num': 'ConsecutiveNums'})
    return logs
