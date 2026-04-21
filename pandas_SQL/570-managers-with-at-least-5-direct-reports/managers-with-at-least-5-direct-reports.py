import pandas as pd

def find_managers(employee: pd.DataFrame) -> pd.DataFrame:
    if employee.empty:
        return employee[['name']]
    df = pd.merge(employee, employee,
                  left_on='managerId', right_on='id',
                  suffixes=('', '_m'))
    
    df = df.groupby(['managerId', 'name_m']).size().reset_index(name='count')
    df = df[df['count'] >= 5]
   
    
    return df[['name_m']].rename(columns={'name_m': 'name'})
