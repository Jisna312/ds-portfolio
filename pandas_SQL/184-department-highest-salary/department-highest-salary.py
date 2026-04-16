import pandas as pd

def department_highest_salary(employee: pd.DataFrame, department: pd.DataFrame) -> pd.DataFrame:
    df = pd.merge(employee,department, left_on ='departmentId',right_on ='id',suffixes=('','_d'))
    max_salary = df.groupby('departmentId')['salary'].transform('max')
    
    # Filter rows where salary == max
    df = df[df['salary'] == max_salary]
    return pd.DataFrame({'Department':df['name_d'],'Employee':df['name'],'Salary':df['salary']})
