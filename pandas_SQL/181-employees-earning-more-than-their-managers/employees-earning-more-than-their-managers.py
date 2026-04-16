import pandas as pd

def find_employees(employee: pd.DataFrame) -> pd.DataFrame:
    df = pd.merge(
        employee, employee,
        left_on='managerId',
        right_on='id',
        how='inner',
        suffixes=('_emp', '_mgr')
    )
    
    df = df[df['salary_emp'] > df['salary_mgr']]
    
    return pd.DataFrame({'Employee': df['name_emp']})
    
