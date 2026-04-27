def sales_analysis(sales: pd.DataFrame) -> pd.DataFrame:
    min_year = sales.groupby('product_id')['year'].transform('min')
    
    result = sales[sales['year'] == min_year]
    
    result = result.rename(columns={'year': 'first_year'})
    
    return result[['product_id', 'first_year', 'quantity', 'price']]
