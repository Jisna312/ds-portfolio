import pandas as pd

def second_highest_salary(employee: pd.DataFrame) -> pd.DataFrame:
   second = employee[employee['salary']<employee['salary'].max()]['salary'].max()
   return pd.DataFrame({'SecondHighestSalary': [second]})
    
