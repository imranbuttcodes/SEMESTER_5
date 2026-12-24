import pandas as pd


main_sales_df = pd.read_csv('online_retail_II.csv')

print(main_sales_df.head())
print(main_sales_df.isna().sum())

print("Before Droping Rows")

print(main_sales_df.isnull().sum())

main_sales_df.dropna(subset=['Customer ID'], inplace=True)

print("After Droping Rows")

print(main_sales_df.isnull().sum())

main_sales_df['InvoiceDate'] = main_sales_df['InvoiceDate'].ffill()


print("After Filling Missing values in InvoiceDate\n")

print(main_sales_df.isnull().sum())


returns_df = main_sales_df[main_sales_df['Quantity'] < 0]
print()
print(returns_df.head())

main_sales_df = main_sales_df[main_sales_df['Quantity'] >= 0]

print(main_sales_df)



main_sales_df['InvoiceDate'] = pd.to_datetime(main_sales_df['InvoiceDate'])

returns_df['InvoiceDate'] = pd.to_datetime(returns_df['InvoiceDate'])

print(main_sales_df['InvoiceDate'].dtype)



main_sales_df['Total_Spent'] = main_sales_df['Quantity'] * main_sales_df['Price']

main_sales_df['Month'] = main_sales_df['InvoiceDate'].dt.month
main_sales_df['DayOfWeek'] = main_sales_df['InvoiceDate'].dt.day_name()

print(main_sales_df['Country'].value_counts().head(10).index)

region_df = pd.DataFrame({
    'Country': [
        'United Kingdom', 'Germany', 'EIRE',
        'France', 'Netherlands', 'Spain',
        'Belgium', 'Switzerland', 'Portugal',
        'Australia'
    ],
    'Region': [
        'UK', 'Europe', 'Europe',
        'Europe', 'Europe', 'Europe',
        'Europe', 'Europe', 'Europe',
        'Rest of World'
    ]
})


main_sales_df = pd.merge(
    main_sales_df, region_df, on='Country', how='left'
)

print()

print(main_sales_df)
top_5_customers = main_sales_df.groupby('Customer ID')['Total_Spent'].sum().nlargest(5)
print("Top 5 customers by total spent:\n", top_5_customers)

pivot_table =pd.pivot_table(main_sales_df,values='Total_Spent', columns='Month', index='DayOfWeek', aggfunc='mean')
print('Pivot table\n')
print(pivot_table)

print()
print()
print(main_sales_df.groupby('Region')['Price'].mean())

import scipy.stats as st

main_sales_df['Z_Score'] = st.zscore(main_sales_df['Quantity'])

outliers_df = main_sales_df[main_sales_df['Z_Score'] > 3]

print("\nOUTLIERS\n")

print(outliers_df.head())

print("Total Outliers:", len(outliers_df), "\n")


uk_sales = main_sales_df[
    main_sales_df['Region'] == 'UK'
]['Total_Spent'].dropna()

europe_sales = main_sales_df[
    main_sales_df['Region'] == 'Europe'
]['Total_Spent'].dropna()

t_statistic, p_value = st.ttest_ind(
    uk_sales, 
    europe_sales,
    equal_var=False
)

print("\nHypothesis Testing Results:")
print("UK Average:", uk_sales.mean())
print("Europe Average:", europe_sales.mean())
print("T-Statistic:", t_statistic)
print("P-Value:", p_value)

alpha = 0.05

if p_value < alpha:
    print("Reject H0")
    print("There is a statistically significant difference.")
else:
    print("Fail to reject H0")
    print("There is insufficient evidence of a significant difference.")